from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.feedback import UserFeedback
from app.schemas.feedback import FeedbackCreate
from app.services.reward_service import compute_reward

router = APIRouter(prefix="/feedback", tags=["Feedback"])


@router.post("/")
def submit_feedback(
    feedback: FeedbackCreate,
    db: Session = Depends(get_db),
):
    reward = compute_reward(feedback.outcome)

    db_feedback = UserFeedback(
        fabric_id=feedback.fabric_id,
        outcome=feedback.outcome,
        user_rating=feedback.user_rating,
        comment=feedback.comment,
        reward=reward,
    )

    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)

    return {
        "message": "Feedback recorded",
        "reward": reward,
    }
