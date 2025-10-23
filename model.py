"""Machine learning model for cloth drying prediction."""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

class DryingTimePredictor:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X, y):
        """Train the model with given features and target."""
        
        # Split the data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train the model
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test_scaled)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        self.is_trained = True
        
        return {
            'mae': mae,
            'r2_score': r2,
            'test_predictions': y_pred.tolist(),
            'test_actual': y_test.tolist()
        }
    
    def predict(self, features):
        """Make prediction for given features."""
        
        if not self.is_trained:
            raise ValueError("Model must be trained before making predictions")
        
        # Ensure features is 2D array
        if len(np.array(features).shape) == 1:
            features = [features]
        
        # Scale features
        features_scaled = self.scaler.transform(features)
        
        # Make prediction
        prediction = self.model.predict(features_scaled)
        
        return prediction[0] if len(features) == 1 else prediction
    
    def save_model(self, filepath):
        """Save the trained model and scaler."""
        
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'is_trained': self.is_trained
        }
        
        joblib.dump(model_data, filepath)
    
    def load_model(self, filepath):
        """Load a trained model and scaler."""
        
        try:
            model_data = joblib.load(filepath)
            self.model = model_data['model']
            self.scaler = model_data['scaler']
            self.is_trained = model_data['is_trained']
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False

def train_and_save_model():
    """Train the model with sample data and save it."""
    
    from data_preprocessing import create_sample_dataset
    
    # Create dataset
    data = create_sample_dataset()
    
    # Features and target
    X = data[['temperature', 'humidity', 'wind_speed', 'fabric_type', 'thickness']]
    y = data['drying_time']
    
    # Train model
    predictor = DryingTimePredictor()
    metrics = predictor.train(X, y)
    
    # Save model
    predictor.save_model('drying_model.pkl')
    
    print("✅ Model trained and saved successfully!")
    print(f"📊 Model Performance:")
    print(f"   Mean Absolute Error: {metrics['mae']:.2f} minutes")
    print(f"   R² Score: {metrics['r2_score']:.3f}")
    
    return predictor, metrics

if __name__ == "__main__":
    train_and_save_model()