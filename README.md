# Sentiment Classification Microservice

This FastAPI service predicts whether a text review is positive or negative.

Endpoint: `POST /predict`

Example input:

```json
{
  "text": "The movie was excellent and I really enjoyed it."
}
```

Example output:

```json
{
  "prediction": "positive",
  "confidence": 0.94
}
```