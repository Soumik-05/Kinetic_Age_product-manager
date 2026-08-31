from fastapi import APIRouter, HTTPException
from backend.app.models.schemas import FinalEvaluationResponse
from backend.app.agents.evaluator_agent import EvaluatorAgent

router = APIRouter()

@router.get("/session/{session_id}/evaluate", response_model=FinalEvaluationResponse)
def get_evaluation(session_id: str):
    try:
        return EvaluatorAgent.evaluate_session(session_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
