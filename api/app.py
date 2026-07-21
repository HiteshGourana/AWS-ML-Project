import os
import sys
import requests

# Force Python to look in the current working directory inside Docker
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from config.settings import API_GATEWAY_URL, HOST, PORT

app = FastAPI(title="Student Marks Predictor API")

# Setup CORS middleware so the HTML frontend can communicate with the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================
# Request Schema
# ==========================

class Student(BaseModel):
    maths: float
    english: float


# ==========================
# Prediction Endpoint
# ==========================

@app.post("/predict")
def predict(student: Student):
    """
    Accepts Maths and English scores and returns a predicted Physics mark.
    The request is forwarded to the AWS SageMaker model via API Gateway.
    """
    payload = student.model_dump()

    try:
        response = requests.post(
            API_GATEWAY_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30,
        )
        response.raise_for_status()

        prediction = response.json()

        return {
            "status": "success",
            "prediction": prediction,
        }

    except requests.exceptions.HTTPError:
        raise HTTPException(
            status_code=response.status_code,
            detail=response.text,
        )

    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT)
