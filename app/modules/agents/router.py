from fastapi import APIRouter, HTTPException
from app.modules.agents.services import run_agent

router = APIRouter(prefix="/agents", tags=["agents"])

@router.post("/run", response_model=str)
def run_agent_endpoint(prompt: str, max_steps: int = 5):
    try:
        result = run_agent(prompt, max_steps)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))