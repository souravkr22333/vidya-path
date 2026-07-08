# College Predictor ML Model - Interview Guide

## 1. Overview
**Model Purpose**: Predicts admission probability for engineering colleges (IITs, NITs, IIITs, etc.) based on JEE Main/Advanced ranks, user category, preferred branches, and college types.

**Primary Use Case**: Given a student's rank, the model predicts:
- Expected closing ranks for colleges/branches
- Admission probability (Very High, High, Medium, Low)
- Confidence scores for predictions
- Sorted list of recommended colleges/branches

**Saved Model**: `backend/media/models/college_predictor_model.joblib`

## 2. Model Architecture - CollegePredictor Class
**Location**: `backend/prediction/ml_model.py`

### Key Components:
```
CollegePredictor
├── Ensemble Model (VotingRegressor)
│   ├── GradientBoostingRegressor (300 estimators, depth=10)
│   ├── RandomForestRegressor (200 estimators, depth=15)
│   └── ExtraTreesRegressor (200 estimators, depth=15)
├── StandardScaler (feature scaling)
├── PolynomialFeatures (degree=2, interaction_only)
├── SelectKBest (feature selection)
└── LabelEncoders (categorical features)
```

### Feature Engineering (9 features):
```
1. year (numerical)
2. college_category (encoded: IIT=high, PRIVATE=low)
3. branch (encoded)
4. quota (encoded)
5. exam_type (MAINS/ADVANCED)
6. nirf_ranking (numerical)
7. rank_diff (year-over-year cutoff change)
8. college_competitiveness (precomputed: IIT=1.0, PRIVATE=0.3)
9. branch_popularity (precomputed: CSE=1.0, MINING=0.4)
```

**Target Variable**: `closing_rank` (predicted cutoff rank)

## 3. Training Pipeline
**Triggered by**: `POST /api/train-model/` endpoint in `views.py`

```python
1. prepare_data() → Extract from CutoffData model
2. add_engineered_features() → Add competitiveness scores
3. Encode categoricals (LabelEncoder)
4. Feature selection (SelectKBest, f_regression)
5. Polynomial features (degree=2)
6. Scale features (StandardScaler)
7. Train ensemble VotingRegressor
8. Cross-validation (2-5 folds based on data size)
9. Save model (joblib.dump)
```

**Performance Metrics** (from training):
- **MAE**: Measures average prediction error in ranks
- **R²**: Explained variance
- **CV-MAE**: Cross-validated MAE

## 4. Prediction Pipeline
**Entry Point**: `PredictCollegesView.post()` → `predict_admission_probability()`

```python
Input: {'jee_mains_rank': 2000, 'preferred_college_types': ['NIT'], 'category': 'GEN'}

1. Load model: CollegePredictor.load_model('college_predictor_model.joblib')
2. For each College:
   a. Filter by preferences (branch, college_type)
   b. Get latest CutoffData for category/exam_type
   c. Compute rank_diff from previous year
   d. Encode + transform features
   e. Predict expected closing_rank
3. Convert to probability:
   rank_ratio = student_rank / predicted_cutoff
   Very High: ratio ≤ 0.8 (95% confidence)
   High: ratio ≤ 0.9 (85%)
   Medium: ratio ≤ 1.0 (70%)
   Low: ratio ≤ 1.1 (40%)
4. Sort: chance → NIRF → confidence
5. Filter: Show only Medium+ chances (fallback to top 10)
```

**Output Format**:
```json
{
  \"college_name\": \"NIT Trichy\",
  \"predicted_chance\": \"High\",
  \"prediction_confidence\": 0.85,
  \"predicted_cutoff\": 1800,
  \"current_cutoff\": 2000
}
```

## 5. Data Sources
**Database Tables** (`backend/prediction/models.py`):
```
College: name, category(IIT/NIT/...), branch(CSE/ECE/...), nirf_ranking
CutoffData: college(FK), year, category(GEN/OBC/...), closing_rank, exam_type
```

**CSV Sources** (imported via `import_data.py`):
- `comprehensive_college_data.csv`
- `itt_college_data.csv`
- `nit_college_data.csv`

## 6. Key Algorithms & Techniques

| Technique | Purpose | Parameters |
|-----------|---------|------------|
| **VotingRegressor** | Ensemble predictions | Weights equal across 3 models |
| **GradientBoosting** | Tree-based regression | 300 trees, lr=0.05, depth=10 |
| **RandomForest** | Bagging trees | 200 trees, depth=15 |
| **PolynomialFeatures** | Capture interactions | degree=2, interaction_only |
| **SelectKBest** | Reduce noise | f_regression scoring |
| **Trend Analysis** | Year-over-year | `rank_diff = prev - current` |

## 7. Interview Questions & Answers

### **Q1: Why ensemble model?**
**A**: Combines strengths of GradientBoosting (gradient descent optimization), RandomForest (bagging), and ExtraTrees (random splits). VotingRegressor averages predictions for stability. Better generalization than single model.

### **Q2: How do you handle categorical features?**
**A**: LabelEncoder for training data. During inference, unseen categories default to 0. Precomputed scores for `college_competitiveness` and `branch_popularity` avoid encoding issues.

### **Q3: Feature engineering details?**
**A**: 
- `rank_diff`: Captures cutoff trends
- `college_competitiveness`: Domain knowledge (IIT > NIT > PRIVATE)
- `branch_popularity`: CSE > ECE > core branches
- NIRF ranking as proxy for quality

### **Q4: Probability calculation?**
**A**: `rank_ratio = student_rank / predicted_cutoff`. Thresholds empirically set:
```
ratio ≤ 0.8 → Very High (95%)
ratio ≤ 0.9 → High (85%)
ratio ≤ 1.0 → Medium (70%)
```
Adjusted by college category (IITs more competitive).

### **Q5: Model evaluation?**
**A**: 
- **MAE**: Absolute rank prediction error
- **R²**: Variance explained  
- **Cross-validation**: 2-5 folds (data-dependent)
- **Business metric**: Top-3 accuracy for admission chances

### **Q6: Production considerations?**
**A**:
- Model saved as joblib (serializable sklearn objects)
- Fallback to rule-based if ML fails
- Lazy loading in API view
- Cached cutoff queries

### **Q7: Scalability?**
**A**: 
- Predicts for ~1000 colleges in <1s
- Feature computation vectorized (pandas/numpy)
- Ensemble parallelized (n_jobs=-1)

### **Q8: Future improvements?**
**A**:
1. **More data**: 2024 cutoffs, state ranks
2. **Deep learning**: TabNet/LightGBM for larger datasets  
3. **Personalization**: Student 12th marks, board
4. **Online learning**: Retrain monthly
5. **Explainability**: SHAP values per prediction

## 8. Testing & Validation
**Files**: `test_ml_model.py`, `comprehensive_test.py`
```
✅ Model training (MAE/R²)
✅ Prediction pipeline  
✅ Save/Load joblib
✅ Edge cases (no data, unseen categories)
✅ Rank 15000+ scenarios
```

**Sample Metrics**:
```
MAE: ~500-1000 ranks
R²: 0.85-0.95
CV-MAE: Similar to training MAE
```

## 9. Deployment Flow
```
1. python manage.py import_data → Load CSVs
2. POST /api/train-model/ → Train & save model
3. Production: Load model on first prediction
4. Frontend: POST rank → API → ML prediction → Results
```

This model powers a complete college predictor system used by Class 12 students and counselors!
