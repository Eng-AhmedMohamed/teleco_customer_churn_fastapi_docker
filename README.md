# Telecom Customer Churn Prediction API

This project is a **FastAPI** application wrapped in **Docker** to predict customer churn for a telecom company.  
It uses a pre-trained machine learning model (`teleCo_model_encoders.pkl`).

---

## Project Structure

```
teleco_customer_churn_fastapi_docker/
├── app/
│   ├── main.py              # FastAPI app with prediction endpoint
│   ├── model.py             # Pydantic models and validation
│   ├── requirements.txt     # Python dependencies
│   └── __init__.py
├── model/
│   └── teleCo_model_encoders.pkl  # Trained ML model + encoders
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
├── notebook/
│   └── teleco customer churn.ipynb
├── outputs/
├── Dockerfile
├── README.md
```

---

## Features

- **FastAPI** for serving ML predictions
- **Pydantic validation** for numeric and categorical inputs
- **Swagger UI** auto-generated at `/docs`
- **Dockerized** for easy deployment

---

## Build & Run with Docker

### 1️⃣ Build the image

```bash
docker build -t telecom-churn .
```

### 2️⃣ Run the container

```bash
docker run -p 8000:8000 telecom-churn
```

### 3️⃣ Open in browser

- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- Root endpoint: [http://localhost:8000/](http://localhost:8000/)

---

## Example Request (JSON)

```json
{
  "gender": "Male",
  "SeniorCitizen": 0,
  "Partner": "Yes",
  "Dependents": "No",
  "tenure": 12,
  "PhoneService": "Yes",
  "MultipleLines": "No",
  "InternetService": "DSL",
  "OnlineSecurity": "No",
  "OnlineBackup": "Yes",
  "DeviceProtection": "No",
  "TechSupport": "No",
  "StreamingTV": "Yes",
  "StreamingMovies": "No",
  "Contract": "Month-to-month",
  "PaperlessBilling": "Yes",
  "PaymentMethod": "Electronic check",
  "MonthlyCharges": 70.35,
  "TotalCharges": 845.5
}
```

---

## Example Response

```json
{
  "churn": true,
  "probability": 0.82
}
```

---

## Development (without Docker)

```bash
# Install dependencies
pip install -r app/requirements.txt

# Run FastAPI app
uvicorn app.main:app --reload
```

---

## Notes

- `--reload` should only be used for development, not in production.
- Make sure Python 3.10+ is installed if running outside Docker.
- The ML model (`teleCo_model_encoders.pkl`) must be present inside `model/`.

---
