
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.gemini_service import generate_ai_response

router = APIRouter()


class AnalysisRequest(BaseModel):
    startup_idea: str
    conversation_history: list[dict] = []


@router.post("/generate")
def generate_analysis(request: AnalysisRequest):
    try:
        prompt = f"""
You are an expert startup analyst.

Analyze the following startup idea using the interview answers.

Startup idea:
{request.startup_idea}

Interview conversation:
{request.conversation_history}

Evaluate these areas:
1. Problem clarity
2. Target customers
3. Market demand
4. Competition
5. Revenue model
6. Feasibility
7. Growth potential

Return your analysis in valid JSON only, using this exact structure:

{{
    "score": 75,
    "verdict": "Promising",
    "summary": "A short summary of the startup idea.",
    "success_reasons": [
        "Reason one",
        "Reason two"
    ],
    "failure_risks": [
        "Risk one",
        "Risk two"
    ],
    "improvements": [
        "Suggestion one",
        "Suggestion two"
    ]
}}

Rules:
- Score must be between 0 and 100.
- Base the score on available evidence, not guesses.
- If information is missing, mention that uncertainty.
- Return valid JSON without Markdown formatting.
"""

        ai_response = generate_ai_response(prompt)

        return {
            "success": True,
            "analysis": ai_response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Startup analysis failed: {str(e)}"
        )
