from fastapi import FastAPI
import joblib
import pandas as pd
from app.model import CustomerData

# Load model and encoders
data = joblib.load("model/teleCo_model_encoders.pkl")
model = data["model"]
encoders = data["encoders"]

# ===== FastAPI App =====
app = FastAPI(title="Telecom Customer Churn Prediction")

@app.post("/predict")
def predict_churn(data: CustomerData):
    # Convert input to DataFrame
    input_df = pd.DataFrame([data.dict()])

    if "Churn" in input_df.columns:
        input_df = input_df.drop(columns=["Churn"])

    # Encode categorical columns
    for col, encoder in encoders.items():
            if col in input_df.columns:
                input_df[col] = encoder.transform(input_df[col])

    # Prediction
    prediction = model.predict(input_df)[0]
    prediction_proba = model.predict_proba(input_df)[0][1]

    return {
        "churn": bool(prediction),
        "probability": round(float(prediction_proba), 2)
    }
