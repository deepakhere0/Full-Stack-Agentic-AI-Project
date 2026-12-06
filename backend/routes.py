from fastapi import APIRouter
import httpx, os
from backend.schemas import ChatRequest, ChatResponse
from agent.runner import run_agent

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    response = run_agent(req.prompt)
    return {"response": response}

@router.get("/models")
def list_models():
    key = os.getenv("GROQ_API_KEY", "")
    if not key:
        return {"error": "GROQ_API_KEY not set"}
    r = httpx.get(
        "https://api.groq.com/openai/v1/models",
        headers={"Authorization": f"Bearer {key}"},
        timeout=10,
    )
    return r.json()
