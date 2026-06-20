from pathlib import Path

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Sentiment Classification Microservice",
    description="Predicts whether a text review has positive or negative sentiment.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

MODEL_PATH = Path(__file__).parent / "sentiment_model.joblib"
model = joblib.load(MODEL_PATH)


class ReviewInput(BaseModel):
    text: str = Field(..., min_length=1, example="The movie was excellent and I really enjoyed it.")


class PredictionOutput(BaseModel):
    prediction: str
    confidence: float


@app.get("/")
def home():
    return {
        "message": "Sentiment classification service is running.",
        "prediction_endpoint": "/predict",
        "docs": "/docs"
    }


@app.post("/predict", response_model=PredictionOutput)
def predict_sentiment(review: ReviewInput):
    text = review.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Text input cannot be empty.")

    predicted_label = int(model.predict([text])[0])
    prediction = "positive" if predicted_label == 1 else "negative"

    probabilities = model.predict_proba([text])[0]
    confidence = float(np.max(probabilities))

    return {
        "prediction": prediction,
        "confidence": round(confidence, 4)
    }

@app.get("/sample")
def sample_prediction():
    text = "The movie was excellent and I really enjoyed it."
    predicted_label = int(model.predict([text])[0])
    prediction = "positive" if predicted_label == 1 else "negative"
    probabilities = model.predict_proba([text])[0]
    confidence = float(np.max(probabilities))

    return {
        "input": text,
        "prediction": prediction,
        "confidence": round(confidence, 4)
    }
