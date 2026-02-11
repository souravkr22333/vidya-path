- [x] Delete CSV files: collagedata.csv, additional_college_data.csv, additional_college_data_with_headers.csv
- [x] Clear database records: Delete all College, CutoffData, and PredictionModel records using Django shell
- [x] Delete ML model files: college_predictor_model.joblib from backend/models/ and models/
=======
# TODO: Setup Backend ML Model for College Prediction

- [x] Import NIT college data from nit_college_data.csv into database (672 colleges, 3360 cutoffs created)
- [ ] Train ML model using imported data
- [ ] Save trained model to file
- [ ] Test the trained model

# ML Model Workflow: College Admission Prediction (From Input to Output)

## 1. Data Collection and Preparation
- [x] Load historical cutoff data from CSV files (nit_college_data.csv, itt_college_data.csv)
- [x] Map and standardize college categories (IIT, NIT, IIIT, GFTI, STATE, PRIVATE)
- [x] Map and standardize branch names (CSE, ECE, ME, EE, etc.)
- [x] Create College and CutoffData records in database
- [x] Handle data cleaning and validation
- **Function:** `import_college_data()` in `backend/import_data.py`

## 2. Feature Engineering
- [ ] Extract features: year, college_category, branch, quota, exam_type, nirf_ranking, rank_diff
- [ ] Add engineered features: college_competitiveness, branch_popularity, year_factor
- [ ] Encode categorical variables using LabelEncoder
- [ ] Apply feature selection (SelectKBest with f_regression)
- [ ] Generate polynomial features for non-linear relationships
- [ ] Scale features using StandardScaler
- **Functions:** `prepare_data()`, `add_engineered_features()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## 3. Model Training
- [ ] Initialize ensemble model (VotingRegressor with GradientBoosting, RandomForest, ExtraTrees)
- [ ] Split data into training and testing sets (80/20)
- [ ] Train the model on historical cutoff data to predict closing ranks
- [ ] Perform cross-validation for robust evaluation
- [ ] Calculate performance metrics (MAE, MSE, R²)
- **Function:** `train_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## 4. Model Evaluation and Tuning
- [ ] Evaluate model on test set
- [ ] Analyze feature importance
- [ ] Fine-tune hyperparameters if needed
- [ ] Validate model performance across different college categories
- **Function:** `train_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## 5. Model Saving
- [ ] Save trained model, scaler, encoders, and feature transformers to joblib file
- [ ] Store model file in backend/models/college_predictor_model.joblib
- **Function:** `save_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## 6. Prediction Input Processing
- [ ] Receive user input: JEE Mains/Advanced rank, category, preferred branches, preferred college types
- [ ] Determine exam type (ADVANCED for IITs, MAINS for others)
- [ ] Validate input data using PredictionInputSerializer
- **Function:** `post()` method in `PredictCollegesView` class (`backend/prediction/views.py`)

## 7. Feature Preparation for Prediction
- [ ] Load saved model and preprocessing components
- [ ] Prepare features for each college-branch combination
- [ ] Encode categorical features using saved encoders
- [ ] Apply polynomial features and scaling
- **Function:** `predict_admission_probability()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## 8. Model Prediction
- [ ] Predict expected closing rank for each college using trained model
- [ ] Calculate rank ratio (user_rank / predicted_cutoff)
- [ ] Determine admission chance based on rank ratio thresholds
- [ ] Adjust confidence based on college competitiveness and trends
- **Function:** `predict_admission_probability()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## 9. Post-processing and Output Formatting
- [ ] Filter results by user preferences (branches, college types)
- [ ] Sort results by chance level and NIRF ranking
- [ ] Format output with college details, predicted chance, confidence score
- [ ] Return JSON response with prediction results
- **Function:** `post()` method in `PredictCollegesView` class (`backend/prediction/views.py`)

## 10. API Integration
- [ ] Expose prediction endpoint via Django REST Framework
- [ ] Handle authentication and authorization
- [ ] Implement error handling and logging
- [ ] Provide fallback to rule-based prediction if ML model fails
- **Functions:** `PredictCollegesView` class, `train_model()` function in `backend/prediction/views.py`

# Train Model Working Flow Step by Step

## Step 1: Data Loading
- [ ] Load cutoff data from database using Django ORM
- [ ] Convert data to pandas DataFrame
- [ ] Handle missing values and outliers
- [ ] Ensure data types are correct (e.g., ranks as integers)
- **Function:** `prepare_data()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 2: Feature Engineering
- [ ] Extract base features: year, college_category, branch, quota, exam_type, nirf_ranking
- [ ] Calculate rank_diff (closing_rank - opening_rank)
- [ ] Add engineered features:
  - [ ] college_competitiveness (based on NIRF ranking and category)
  - [ ] branch_popularity (frequency of branch in data)
  - [ ] year_factor (trend over years)
- [ ] Encode categorical variables (college_category, branch, quota, exam_type) using LabelEncoder
- [ ] Apply feature selection using SelectKBest with f_regression
- [ ] Generate polynomial features for non-linear relationships
- [ ] Scale all features using StandardScaler
- **Functions:** `prepare_data()`, `add_engineered_features()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 3: Data Splitting
- [ ] Split data into training and testing sets (80% train, 20% test)
- [ ] Use stratified sampling if possible to maintain category distributions
- [ ] Ensure no data leakage (e.g., same college in train and test)
- **Function:** `train_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 4: Model Initialization
- [ ] Initialize base models:
  - [ ] GradientBoostingRegressor
  - [ ] RandomForestRegressor
  - [ ] ExtraTreesRegressor
- [ ] Create VotingRegressor ensemble with the base models
- [ ] Set hyperparameters (n_estimators, max_depth, etc.) based on initial tuning
- **Function:** `train_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 5: Model Training
- [ ] Fit the VotingRegressor on the training data
- [ ] Monitor training time and resource usage
- [ ] Perform cross-validation (e.g., 5-fold) during training for robustness
- **Function:** `train_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 6: Model Evaluation
- [ ] Predict on test set
- [ ] Calculate metrics: Mean Absolute Error (MAE), Mean Squared Error (MSE), R² score
- [ ] Analyze residuals and prediction errors
- [ ] Check feature importance from the ensemble model
- [ ] Validate performance across different college categories and branches
- **Function:** `train_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 7: Hyperparameter Tuning (if needed)
- [ ] Use GridSearchCV or RandomizedSearchCV on a subset of data
- [ ] Tune parameters for each base model in the ensemble
- [ ] Re-evaluate model after tuning
- **Function:** `train_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 8: Model Saving
- [ ] Save the trained VotingRegressor model to joblib file
- [ ] Save preprocessing components: scaler, label encoders, feature selector, polynomial features
- [ ] Store all in backend/models/college_predictor_model.joblib
- [ ] Update model metadata (training date, data version, performance metrics)
- **Function:** `save_model()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)

## Step 9: Testing and Validation
- [ ] Load the saved model
- [ ] Run predictions on sample data
- [ ] Compare predictions with actual historical cutoffs
- [ ] Ensure model loads correctly and predictions are reasonable
- **Functions:** Test scripts in `backend/test_ml_model.py`, `backend/test_rank_15000.py`

## Step 10: Deployment Preparation
- [ ] Integrate model loading in the prediction service
- [ ] Add error handling for model loading failures
- [ ] Prepare fallback mechanism (rule-based prediction)
- [ ] Document model version and training details
- **Functions:** `PredictCollegesView` class in `backend/prediction/views.py`, `predict_admission_probability()` in `CollegePredictor` class (`backend/prediction/ml_model.py`)
