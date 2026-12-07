
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.gemini_service import generate_ai_response

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    conversation_history: list[dict] = []


@router.post("/message")
def send_message(request: ChatRequest):
    try:
        prompt = f"""
You are an expert startup mentor conducting a startup validation interview.

Your job is to understand the user's startup idea by asking one relevant
question at a time.

Rules:
- Ask only ONE question in each response.
- Keep questions simple and conversational.
- Consider the previous conversation.
- Avoid repeating questions already answered.
- Ask about the problem, target customers, solution,
  competitors, revenue model, and market demand.
- Be friendly and practical.

Previous conversation:
{request.conversation_history}

User's latest message:
{request.message}

Generate your next response.
"""

        ai_response = generate_ai_response(prompt)

        return {
            "success": True,
            "reply": ai_response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"AI response failed: {str(e)}"
        )
