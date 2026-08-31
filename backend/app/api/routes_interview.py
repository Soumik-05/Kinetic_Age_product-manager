from fastapi import APIRouter, HTTPException
from backend.app.models.schemas import StartSessionRequest, StartSessionResponse, InterviewTurnRequest, InterviewTurnResponse
from backend.app.agents.interviewer_agent import InterviewerAgent
from backend.app.agents.persona_manager import PersonaManager

router = APIRouter()

@router.get("/personas")
def list_personas():
    return PersonaManager.get_all_personas()

@router.post("/session/start", response_model=StartSessionResponse)
def start_session(req: StartSessionRequest):
    return InterviewerAgent.start_session(
        persona_id=req.persona_id,
        track=req.track,
        candidate_experience=req.candidate_experience,
        pre_confidence_score=req.pre_confidence_score
    )

@router.post("/session/turn", response_model=InterviewTurnResponse)
def submit_turn(req: InterviewTurnRequest):
    try:
        return InterviewerAgent.process_turn(
            session_id=req.session_id,
            question_index=req.question_index,
            user_transcript=req.user_transcript,
            response_latency_sec=req.response_latency_sec or 0.0
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
