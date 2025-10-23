"""Configuration settings for the cloth drying prediction system."""

RAPIDAPI_KEY = "7f34c16b08mshfa2e09f568343c7p1e4919jsna26d29b9d4c8"
WEATHER_API_HOST = "weatherapi-com.p.rapidapi.com"
DEFAULT_CITY = "Chennai"

# Model parameters
MODEL_FEATURES = ['temperature', 'humidity', 'wind_speed', 'fabric_type', 'thickness']
FABRIC_TYPES = {
    0: 'Cotton',
    1: 'Synthetic',
    2: 'Wool',
    3: 'Linen'
}