# Day 12 - Smart Expense Categorization (Improved)

Xictek Systems AI/ML Internship
**Intern:** Umair Ahmed Siddiqui

## What's New
Added input validation and error handling to the Day 11 API, so it
handles bad input properly instead of crashing.

## How to Run
pip install -r requirements.txt
python "Source Code/train_categorizer.py"
uvicorn "Source Code.main:app" --reload

## Endpoint
POST /categorize

## Valid Example
Input: `{"description": "electricity bill payment"}`
Output: `{"predicted_category": "Utilities", "confidence": 0.5751}`

## Invalid Example
Input: `{"description": "12345"}`
Output: 422 error - "Description must contain letters, not just numbers or symbols."

## Architecture
User -> Mobile App -> Backend/API -> AI Service -> AI Model -> Response

Day 12 Focus: Input Validation, Error Handling, Integration Architecture
