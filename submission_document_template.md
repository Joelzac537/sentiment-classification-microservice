# Sentiment Classification Microservice

**Student:** Joel Thomas Zachariah  
**Course:** EAI6010 - Applications of Artificial Intelligence

## Service Overview

This microservice predicts whether a text review has positive or negative sentiment.

## General Input

The input is a JSON object with one field called `text`.

```json
{
  "text": "The movie was excellent and I really enjoyed it."
}
```

## General Output

The output is a JSON object with the predicted sentiment and confidence score.

```json
{
  "prediction": "positive",
  "confidence": 0.94
}
```

## Service URL

Paste deployed URL here: `<YOUR SERVICE URL>`

## Testing Instructions

Open `<YOUR SERVICE URL>/docs`, choose the `/predict` endpoint, click `Try it out`, enter the sample input, and click `Execute`.

## Availability

The service will remain available until the assignment grade has been posted.