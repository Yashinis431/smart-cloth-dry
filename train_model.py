"""Script to train and save the drying time prediction model."""

from model import train_and_save_model

if __name__ == "__main__":
    print("🚀 Training cloth drying prediction model...")
    predictor, metrics = train_and_save_model()
    print("\n✅ Training completed successfully!")
    print("\n📈 To run the web application, execute:")
    print("   python app.py")