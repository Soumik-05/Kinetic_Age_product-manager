from fastapi import APIRouter
from backend.app.models.schemas import FeedbackSubmissionRequest, AnalyticsMetricsResponse
from backend.app.services.analytics_service import AnalyticsService

router = APIRouter()

@router.post("/feedback")
def submit_feedback(req: FeedbackSubmissionRequest):
    return AnalyticsService.record_feedback(
        session_id=req.session_id,
        post_confidence=req.post_confidence_score,
        nps=req.nps_rating,
        feedback=req.qualitative_feedback or "",
        would_recommend=req.would_recommend
    )

@router.get("/metrics", response_model=AnalyticsMetricsResponse)
def get_metrics():
    return AnalyticsService.get_aggregate_metrics()
