import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, ExtraTreesRegressor, VotingRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler, PolynomialFeatures
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
from sklearn.feature_selection import SelectKBest, f_regression
import joblib
import os
from django.conf import settings

class CollegePredictor:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.label_encoders = {}
        self.feature_selector = None
        self.poly_features = None
        self.features = ['year', 'college_category', 'branch', 'quota', 'exam_type', 'nirf_ranking', 'rank_diff', 'college_competitiveness', 'branch_popularity']
        self.category_competitiveness = {
            'IIT': 1.0,
            'NIT': 0.8,
            'IIIT': 0.7,
            'GFTI': 0.6,
            'STATE': 0.4,
            'PRIVATE': 0.3
        }
        self.branch_popularity = {
            'CSE': 1.0,
            'IT': 0.95,
            'ECE': 0.9,
            'ME': 0.8,
            'EE': 0.75,
            'CHE': 0.6,
            'CE': 0.65,
            'AERO': 0.55,
            'BIOTECH': 0.5,
            'CHEM': 0.45,
            'MINING': 0.4,
            'METALLURGY': 0.35,
            'EARTHQUAKE': 0.3,
            'MATERIALS': 0.4,
            'PHARMA': 0.45,
            'BIOMED': 0.5,
            'ELECTRONICS': 0.85
        }

    def prepare_data(self, cutoff_data):
        """Prepare training data from cutoff records"""
        data = []
        for cutoff in cutoff_data:
            # Calculate rank difference from previous year for trend analysis
            prev_cutoff = cutoff_data.filter(
                college=cutoff.college,
                exam_type=cutoff.exam_type,
                year=cutoff.year-1
            ).first()

            rank_diff = 0
            if prev_cutoff:
                rank_diff = prev_cutoff.closing_rank - cutoff.closing_rank

            data.append({
                'year': cutoff.year,
                'college_category': cutoff.college.category,
                'branch': cutoff.college.branch,
                'quota': cutoff.college.quota,
                'exam_type': cutoff.exam_type,
                'nirf_ranking': cutoff.college.nirf_ranking or 100,  # Default ranking if None
                'rank_diff': rank_diff,
                'closing_rank': cutoff.closing_rank
            })

        return pd.DataFrame(data)

    def train_model(self, cutoff_data):
        """Train the ML model to predict admission probability with advanced techniques"""
        df = self.prepare_data(cutoff_data)

        if df.empty:
            raise ValueError("No training data available")

        # Add engineered features
        df = self.add_engineered_features(df)

        # Encode categorical variables
        categorical_columns = ['college_category', 'branch', 'quota', 'exam_type']
        for col in categorical_columns:
            self.label_encoders[col] = LabelEncoder()
            df[col] = self.label_encoders[col].fit_transform(df[col])

        # Prepare features and target
        X = df[self.features]
        y = df['closing_rank']  # Target is the closing rank

        # Feature selection
        self.feature_selector = SelectKBest(score_func=f_regression, k='all')
        X_selected = self.feature_selector.fit_transform(X, y)

        # Polynomial features for non-linear relationships
        self.poly_features = PolynomialFeatures(degree=2, interaction_only=True, include_bias=False)
        X_poly = self.poly_features.fit_transform(X_selected)

        # Scale features
        self.scaler = StandardScaler()
        X_scaled = self.scaler.fit_transform(X_poly)

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

        # Create ensemble model with multiple algorithms
        gb_model = GradientBoostingRegressor(
            n_estimators=300,
            learning_rate=0.05,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            subsample=0.8
        )

        rf_model = RandomForestRegressor(
            n_estimators=200,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )

        et_model = ExtraTreesRegressor(
            n_estimators=200,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )

        # Voting regressor for ensemble
        self.model = VotingRegressor([
            ('gradient_boosting', gb_model),
            ('random_forest', rf_model),
            ('extra_trees', et_model)
        ])

        self.model.fit(X_train, y_train)

        # Evaluate model
        y_pred = self.model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)

        # Cross-validation score (adjust cv based on sample size)
        n_samples = len(X_scaled)
        cv_folds = min(5, max(2, n_samples // 2))  # At least 2 folds, max 5
        cv_scores = cross_val_score(self.model, X_scaled, y, cv=cv_folds, scoring='neg_mean_absolute_error')
        cv_mae = -cv_scores.mean()

        print(f"Advanced Model trained - MAE: {mae:.2f}, CV-MAE: {cv_mae:.2f}, MSE: {mse:.2f}, R²: {r2:.4f}")
        return mae, r2

    def add_engineered_features(self, df):
        """Add engineered features for better prediction"""
        # College competitiveness score based on category
        df['college_competitiveness'] = df['college_category'].map(self.category_competitiveness).fillna(0.5)

        # Branch popularity score (higher for popular branches)
        df['branch_popularity'] = df['branch'].map(self.branch_popularity).fillna(0.3)

        # Year trend factor
        df['year_factor'] = (df['year'] - df['year'].min()) / (df['year'].max() - df['year'].min())

        return df

    def predict_admission_probability(self, input_data, colleges, cutoff_data):
        """Predict admission probability for given rank and colleges"""
        jee_mains_rank = input_data.get('jee_mains_rank')
        jee_advanced_rank = input_data.get('jee_advanced_rank')
        user_category = input_data.get('category', 'GEN')
        preferred_branches = input_data.get('preferred_branches', [])
        preferred_college_types = input_data.get('preferred_college_types', [])
        
        # Map frontend category to database category
        category_mapping = {
            'GEN': 'GEN',
            'GENERAL': 'GEN',
            'OBC': 'OBC',
            'SC': 'SC',
            'ST': 'ST',
            'EWS': 'EWS',
            'PWD': 'PwD',
            'PwD': 'PwD',
        }
        cutoff_category = category_mapping.get(user_category.upper() if user_category else 'GEN', 'GEN')

        # Determine which rank to use
        if jee_advanced_rank:
            rank = jee_advanced_rank
            exam_type = 'ADVANCED'
        elif jee_mains_rank:
            rank = jee_mains_rank
            exam_type = 'MAINS'
        else:
            return []

        results = []

        fallback_categories = ['GEN', 'OBC', 'SC', 'ST', 'EWS', 'PwD']

        for college in colleges:
            # Filter by preferences
            if preferred_branches and college.branch not in preferred_branches:
                continue
            # Include all college types unless specified
            if preferred_college_types and college.category not in preferred_college_types:
                continue

            # Robust cutoff lookup with fallbacks (category -> other exam_type -> broad categories)
            latest_cutoff = cutoff_data.filter(
                college=college,
                exam_type=exam_type,
                category=cutoff_category
            ).order_by('-year').first()

            if not latest_cutoff:
                # Try alternate exam_type
                alt_exam_type = 'ADVANCED' if exam_type == 'MAINS' else 'MAINS'
                latest_cutoff = cutoff_data.filter(
                    college=college,
                    exam_type=alt_exam_type,
                    category=cutoff_category
                ).order_by('-year').first()

            if not latest_cutoff:
                # Try fallback categories
                latest_cutoff = cutoff_data.filter(
                    college=college,
                    exam_type=exam_type,
                    category__in=fallback_categories
                ).order_by('-year').first()

            if not latest_cutoff:
                continue

            prev_cutoff = cutoff_data.filter(
                college=college,
                exam_type=exam_type,
                year=latest_cutoff.year-1
            ).first()

            current_year = latest_cutoff.year


            rank_diff = 0
            if prev_cutoff:
                rank_diff = prev_cutoff.closing_rank - latest_cutoff.closing_rank

            # Prepare features for prediction
            features = {
                'year': current_year,
                'college_category': college.category,
                'branch': college.branch,
                'quota': college.quota,
                'exam_type': exam_type,
                'nirf_ranking': college.nirf_ranking or 100,
                'rank_diff': rank_diff
            }

            # Add engineered features
            features['college_competitiveness'] = self.category_competitiveness.get(features['college_category'], 0.5)
            features['branch_popularity'] = self.branch_popularity.get(features['branch'], 0.3)
            features['year_factor'] = (features['year'] - 2022) / (2024 - 2022) if 2024 != 2022 else 0

            # Encode categorical features
            encoded_features_dict = {}
            for feature in self.features:
                if feature in self.label_encoders:
                    try:
                        encoded_value = self.label_encoders[feature].transform([features[feature]])[0]
                        encoded_features_dict[feature] = encoded_value
                    except ValueError:
                        # Handle unseen categories
                        encoded_features_dict[feature] = 0
                else:
                    encoded_features_dict[feature] = features[feature]

            # Create DataFrame for feature selection
            features_df = pd.DataFrame([encoded_features_dict])

            # Apply feature selection and polynomial features if available
            if self.feature_selector and self.poly_features:
                encoded_features = self.feature_selector.transform(features_df)
                encoded_features = self.poly_features.transform(encoded_features)
            else:
                encoded_features = features_df.values

            # Scale features
            if self.scaler:
                encoded_features = self.scaler.transform(encoded_features)
            else:
                encoded_features = np.array(encoded_features)

            # Predict expected cutoff rank
            try:
                predicted_cutoff = self.model.predict(encoded_features)[0]
            except Exception:
                predicted_cutoff = latest_cutoff.closing_rank

            # Numeric hardening
            try:
                predicted_cutoff = float(predicted_cutoff)
            except Exception:
                predicted_cutoff = float(latest_cutoff.closing_rank)

            if not np.isfinite(predicted_cutoff) or predicted_cutoff <= 0:
                predicted_cutoff = float(latest_cutoff.closing_rank)

            # Calculate admission probability based on rank vs predicted cutoff
            rank_ratio = rank / predicted_cutoff if predicted_cutoff > 0 else 1


            # Calculate confidence score
            if rank_ratio <= 0.8:
                confidence = 0.95
                chance = "Very High"
            elif rank_ratio <= 0.9:
                confidence = 0.85
                chance = "High"
            elif rank_ratio <= 1.0:
                confidence = 0.7
                chance = "Medium"
            elif rank_ratio <= 1.1:
                confidence = 0.4
                chance = "Low"
            elif rank_ratio <= 1.25:
                confidence = 0.15
                chance = "Very Low"
            else:
                confidence = 0.05
                chance = "Extremely Low"

            # Adjust for college competitiveness
            if college.category == 'IIT':
                confidence *= 0.85
            elif college.category in ['NIT', 'IIIT']:
                confidence *= 1.1
            elif college.category == 'PRIVATE':
                confidence *= 1.2

            results.append({
                'college_name': college.name,
                'branch': college.branch,
                'category': college.category,
                'location': college.location,
                'nirf_ranking': college.nirf_ranking,
                'prediction_confidence': round(confidence, 3),
                'predicted_chance': chance,
                'predicted_cutoff': round(predicted_cutoff),
                'current_cutoff': latest_cutoff.closing_rank,
                'rank_difference': rank - latest_cutoff.closing_rank,
                'exam_type': exam_type
            })

        # Sort by predicted chance (Very High > High > Medium > Low > Very Low) then by NIRF ranking
        chance_order = {'Very High': 5, 'High': 4, 'Medium': 3, 'Low': 2, 'Very Low': 1}
        results.sort(key=lambda x: (chance_order.get(x['predicted_chance'], 0), x['nirf_ranking'] or 999, -x['prediction_confidence']))

        # Filter to show only Medium, High, Very High chances (no Low, Very Low, Extremely Low)
        filtered_results = [r for r in results if r['predicted_chance'] in ['Very High', 'High', 'Medium']]
        
        # If no good chances, still show some low chance colleges
        if not filtered_results:
            filtered_results = results[:10]
        
        # Don't deduplicate - show all college-branch combinations
        # This ensures same college+branch shows same cutoff
        return filtered_results[:50]

    def save_model(self, filename):
        """Save trained model to file"""
        model_path = os.path.join(settings.MEDIA_ROOT, 'models', filename)
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'label_encoders': self.label_encoders,
            'feature_selector': self.feature_selector,
            'poly_features': self.poly_features,
            'features': self.features
        }, model_path)

    def load_model(self, filepath):
        """Load model from file"""
        model_path = os.path.join(settings.MEDIA_ROOT, 'models', filepath)
        loaded_data = joblib.load(model_path)
        self.model = loaded_data['model']
        self.scaler = loaded_data.get('scaler')
        self.label_encoders = loaded_data['label_encoders']
        self.feature_selector = loaded_data.get('feature_selector')
        self.poly_features = loaded_data.get('poly_features')
        self.features = loaded_data['features']
