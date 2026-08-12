from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
import joblib
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("expense_categorizer")

app = FastAPI(title="Smart Expense Categorization - Day 12")

try:
    model = joblib.load("Model/expense_categorizer.pkl")
    logger.info("Model loaded successfully.")
except Exception as e:
    logger.error(f"Failed to load model: {e}")
    model = None

class ExpenseText(BaseModel):
    description: str = Field(..., min_length=2, max_length=200)

    @field_validator("description")
    @classmethod
    def must_contain_letters(cls, value):
        if not any(char.isalpha() for char in value):
            raise ValueError("Description must contain letters, not just numbers or symbols.")
        return value.strip()

def run_prediction(description: str):
    predicted_category = model.predict([description])[0]
    probabilities = model.predict_proba([description])[0]
    confidence = round(max(probabilities), 4)
    return predicted_category, confidence

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unexpected error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"error": "Something went wrong while processing your request. Please try again."}
    )

@app.get("/")
def home():
    return {"message": "Smart Expense Categorization API is running.", "model_loaded": model is not None}

@app.post("/categorize")
def categorize(data: ExpenseText):
    if model is None:
        return JSONResponse(status_code=503, content={"error": "Model is not available right now."})

    predicted_category, confidence = run_prediction(data.description)

    if confidence < 0.15:
        return {
            "description": data.description,
            "predicted_category": "Uncertain",
            "confidence": confidence,
            "note": "Low confidence - suggest manual category selection."
        }

    return {
        "description": data.description,
        "predicted_category": predicted_category,
        "confidence": confidence
    }