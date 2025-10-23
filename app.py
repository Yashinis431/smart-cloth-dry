"""Flask web application for cloth drying prediction."""

from flask import Flask, render_template, request, jsonify
import numpy as np
from model import DryingTimePredictor
from data_preprocessing import fetch_weather_data
from config import FABRIC_TYPES
import os

app = Flask(__name__)

# Global model instance
predictor = DryingTimePredictor()

# Load the model on startup
if os.path.exists('drying_model.pkl'):
    if predictor.load_model('drying_model.pkl'):
        print("✅ Model loaded successfully!")
    else:
        print("❌ Failed to load model. Training new model...")
        from model import train_and_save_model
        predictor, _ = train_and_save_model()
else:
    print("📝 No saved model found. Training new model...")
    from model import train_and_save_model
    predictor, _ = train_and_save_model()

@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html', fabric_types=FABRIC_TYPES)

@app.route('/api/weather')
def get_weather():
    """API endpoint to get current weather data."""
    
    city = request.args.get('city', 'Chennai')
    weather_data = fetch_weather_data(city)
    
    if weather_data:
        return jsonify({
            'success': True,
            'data': weather_data
        })
    else:
        return jsonify({
            'success': False,
            'error': 'Unable to fetch weather data'
        }), 500

@app.route('/api/predict', methods=['POST'])
def predict_drying_time():
    """API endpoint for drying time prediction."""
    
    try:
        data = request.get_json()
        
        # Extract features
        temperature = float(data.get('temperature', 25))
        humidity = float(data.get('humidity', 50))
        wind_speed = float(data.get('wind_speed', 10))
        fabric_type = int(data.get('fabric_type', 0))
        thickness = float(data.get('thickness', 1.0))
        
        # Make prediction
        features = [temperature, humidity, wind_speed, fabric_type, thickness]
        predicted_time = predictor.predict(features)
        
        # Calculate drying status
        drying_status = "Quick Dry" if predicted_time < 90 else "Normal Dry" if predicted_time < 150 else "Slow Dry"
        
        return jsonify({
            'success': True,
            'predicted_time': round(predicted_time, 1),
            'drying_status': drying_status,
            'fabric_name': FABRIC_TYPES.get(fabric_type, 'Unknown')
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/predict', methods=['POST'])
def predict_form():
    """Handle form submission for prediction."""
    
    try:
        # Get form data
        fabric_type = int(request.form.get('fabric_type', 0))
        thickness = float(request.form.get('thickness', 1.0))
        use_weather = request.form.get('use_weather') == 'on'
        
        if use_weather:
            # Fetch current weather
            weather_data = fetch_weather_data()
            if not weather_data:
                raise ValueError("Unable to fetch weather data")
            
            temperature = weather_data['temperature']
            humidity = weather_data['humidity']
            wind_speed = weather_data['wind_speed']
            weather_info = weather_data
        else:
            # Use manual input
            temperature = float(request.form.get('temperature', 25))
            humidity = float(request.form.get('humidity', 50))
            wind_speed = float(request.form.get('wind_speed', 10))
            weather_info = None
        
        # Make prediction
        features = [temperature, humidity, wind_speed, fabric_type, thickness]
        predicted_time = predictor.predict(features)
        
        # Calculate drying status
        drying_status = "Quick Dry" if predicted_time < 90 else "Normal Dry" if predicted_time < 150 else "Slow Dry"
        
        return render_template('index.html', 
                             fabric_types=FABRIC_TYPES,
                             prediction=round(predicted_time, 1),
                             drying_status=drying_status,
                             fabric_name=FABRIC_TYPES.get(fabric_type, 'Unknown'),
                             weather_info=weather_info)
        
    except Exception as e:
        return render_template('index.html', 
                             fabric_types=FABRIC_TYPES,
                             error=f"Prediction error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True, port=5000)