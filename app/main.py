# app/main.py

from fastapi import FastAPI
import joblib
import numpy as np
import os
from .schemas import HeartDiseaseInput

app = FastAPI(title="Heart Disease Prediction API")

model = None
# This list MUST match the feature columns used during model training
FEATURE_NAMES = [
    'age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 
    'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'
]

# --- Model Loading (Runs when the application starts) ---
@app.on_event("startup")
def load_model():
    global model
    model_path = os.path.join(os.path.dirname(__file__), '..', 'model', 'heart_model.joblib')
    
    try:
        model = joblib.load(model_path)
        print("ML Model loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")

# --- GET /health ---
@app.get("/health", tags=["Status"])
def health_check():
    return {"status": "OK", "model_loaded": model is not None}

# --- GET /info ---
@app.get("/info", tags=["Status"])
def model_info():
    return {
        "model_type": "Trained Classifier" if model else "N/A",
        "feature_list": FEATURE_NAMES
    }

# --- POST /predict ---
@app.post("/predict", tags=["Prediction"])
def predict_heart_disease(request_data: HeartDiseaseInput):
    
    if model is None:
        return {"error": "Model not loaded. Cannot predict."}

    # Extract data from Pydantic model into a list, ensuring correct order
    data_list = [getattr(request_data, feature) for feature in FEATURE_NAMES]
    
    # Reshape the list for the model (expects a 2D array)
    input_array = np.array([data_list])
    
    # Perform prediction
    prediction = model.predict(input_array)[0]
    
    # Return the result
    # Assumes 1 is Heart Disease Presence and 0 is Absence
    result = {"heart_disease": bool(prediction)}
    
    return result