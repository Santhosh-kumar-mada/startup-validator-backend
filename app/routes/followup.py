
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.gemini_service import generate_ai_response

router = APIRouter()


class FollowUpRequest(BaseModel):
    startup_idea: str
    analysis: str
    message: str
    conversation_history: list[dict] = []


@router.post("/chat")
def continue_chat(request: FollowUpRequest):
    try:
        prompt = f"""
You are an experienced startup mentor.

The user has already completed a startup validation analysis.

STARTUP IDEA:
{request.startup_idea}

STARTUP ANALYSIS:
{request.analysis}

PREVIOUS FOLLOW-UP CONVERSATION:
{request.conversation_history}

USER'S LATEST QUESTION:
{request.message}

Instructions:
- Answer the user's question directly.
- Use the startup idea and analysis as context.
- Give practical and realistic suggestions.
- Explain things in simple language.
- Do not repeat the entire analysis.
- If the user asks how to improve their score, explain specific actions.
- Be friendly and conversational.
"""

        ai_response = generate_ai_response(prompt)

        return {
            "success": True,
            "reply": ai_response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Follow-up chat failed: {str(e)}"
        )
