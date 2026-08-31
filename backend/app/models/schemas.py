from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class StartSessionRequest(BaseModel):
    persona_id: str = "alex_tech"
    track: str = "Software Engineering"
    candidate_experience: str = "Fresh Graduate / Early Career"
    pre_confidence_score: int = Field(default=3, ge=1, le=5)

class StartSessionResponse(BaseModel):
    session_id: str
    persona_name: str
    persona_role: str
    persona_greeting: str
    first_question: str
    total_questions: int

class InterviewTurnRequest(BaseModel):
    session_id: str
    question_index: int
    user_transcript: str
    response_latency_sec: Optional[float] = 0.0

class InterviewTurnResponse(BaseModel):
    avatar_reaction: str
    interviewer_feedback: str
    next_question: Optional[str] = None
    is_completed: bool = False
    progress_percentage: int

class TurnEvaluation(BaseModel):
    question: str
    user_answer: str
    star_score: int
    technical_score: int
    clarity_score: int
    critique: str
    exemplar_rewrite: str

class FinalEvaluationResponse(BaseModel):
    session_id: str
    overall_score: int
    hiring_recommendation: str
    star_method_score: int
    technical_depth_score: int
    verbal_clarity_score: int
    ownership_score: int
    confidence_score: int
    strengths: List[str]
    critical_blind_spots: List[str]
    turn_evaluations: List[TurnEvaluation]
    actionable_takeaway: str

class FeedbackSubmissionRequest(BaseModel):
    session_id: str
    post_confidence_score: int = Field(ge=1, le=5)
    nps_rating: int = Field(ge=1, le=10)
    qualitative_feedback: Optional[str] = ""
    would_recommend: bool = True

class AnalyticsMetricsResponse(BaseModel):
    total_sessions_started: int
    total_sessions_completed: int
    completion_rate_percent: float
    average_overall_score: float
    average_pre_confidence: float
    average_post_confidence: float
    average_nps: float
    recent_testimonials: List[Dict[str, Any]]
