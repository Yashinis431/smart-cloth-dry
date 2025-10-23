"""Data preprocessing and weather fetching utilities."""

import requests
import pandas as pd
from config import RAPIDAPI_KEY, WEATHER_API_HOST, DEFAULT_CITY

def fetch_weather_data(city=DEFAULT_CITY):
    """Fetch current weather data from WeatherAPI."""
    
    url = f"https://{WEATHER_API_HOST}/current.json"
    
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": WEATHER_API_HOST
    }
    
    params = {
        "q": city
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        weather_info = {
            'temperature': data['current']['temp_c'],
            'humidity': data['current']['humidity'],
            'wind_speed': data['current']['wind_kph'],
            'condition': data['current']['condition']['text'],
            'location': f"{data['location']['name']}, {data['location']['country']}"
        }
        
        return weather_info
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None
    except KeyError as e:
        print(f"Error parsing weather data: {e}")
        return None

def create_sample_dataset():
    """Create a sample dataset for training the model."""
    
    # Expanded dataset with more realistic values
    data = {
        'temperature': [25, 30, 35, 20, 28, 32, 18, 26, 38, 22, 29, 33, 24, 27, 31],
        'humidity': [40, 50, 60, 80, 45, 35, 85, 55, 30, 75, 48, 42, 65, 52, 38],
        'wind_speed': [5, 8, 12, 3, 10, 15, 2, 7, 18, 4, 9, 14, 6, 11, 16],
        'fabric_type': [0, 1, 0, 2, 1, 0, 3, 1, 0, 2, 1, 0, 3, 1, 0],  # 0:Cotton, 1:Synthetic, 2:Wool, 3:Linen
        'thickness': [1.0, 0.8, 1.2, 2.0, 0.9, 1.1, 2.5, 0.7, 1.3, 1.8, 1.0, 0.9, 2.2, 0.8, 1.1],
        'drying_time': [120, 90, 75, 180, 100, 60, 240, 85, 45, 150, 95, 70, 200, 88, 65]
    }
    
    return pd.DataFrame(data)

def preprocess_features(temperature, humidity, wind_speed, fabric_type, thickness):
    """Preprocess input features for prediction."""
    
    # Normalize features (simple min-max scaling based on expected ranges)
    temp_norm = max(0, min(1, (temperature - 10) / 40))  # 10-50°C range
    humidity_norm = max(0, min(1, humidity / 100))        # 0-100% range
    wind_norm = max(0, min(1, wind_speed / 30))           # 0-30 kph range
    fabric_norm = fabric_type / 3                         # 0-3 fabric types
    thickness_norm = max(0, min(1, (thickness - 0.5) / 2)) # 0.5-2.5 thickness range
    
    return [temp_norm, humidity_norm, wind_norm, fabric_norm, thickness_norm]