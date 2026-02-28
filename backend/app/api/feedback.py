from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models import UserFeedback, Itinerary, POI
from app.schemas import UserFeedbackCreate, UserFeedbackResponse

router = APIRouter(prefix="/api/v1/feedback", tags=["feedback"])


@router.post("/", response_model=UserFeedbackResponse)
def submit_feedback(
    user_id: int,
    feedback: UserFeedbackCreate,
    db: Session = Depends(get_db)
):
    """Submit user feedback for model training."""
    feedback_record = UserFeedback(
        user_id=user_id,
        itinerary_id=feedback.itinerary_id,
        poi_id=feedback.poi_id,
        rating=feedback.rating,
        carbon_acceptable=feedback.carbon_acceptable,
        would_recommend=feedback.would_recommend,
        comments=feedback.comments
    )
    
    db.add(feedback_record)
    db.commit()
    db.refresh(feedback_record)
    
    return feedback_record


@router.get("/user/{user_id}")
def get_user_feedback(user_id: int, db: Session = Depends(get_db)):
    """Get all feedback from a user."""
    feedbacks = db.query(UserFeedback).filter(
        UserFeedback.user_id == user_id
    ).all()
    
    return [
        {
            "id": f.id,
            "rating": f.rating,
            "carbon_acceptable": f.carbon_acceptable,
            "would_recommend": f.would_recommend,
            "created_at": f.created_at
        }
        for f in feedbacks
    ]


@router.get("/itinerary/{itinerary_id}")
def get_itinerary_feedback(itinerary_id: int, db: Session = Depends(get_db)):
    """Get all feedback for an itinerary."""
    feedbacks = db.query(UserFeedback).filter(
        UserFeedback.itinerary_id == itinerary_id
    ).all()
    
    if not feedbacks:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No feedback found for this itinerary"
        )
    
    avg_rating = sum(f.rating for f in feedbacks) / len(feedbacks)
    carbon_acceptable_count = sum(
        1 for f in feedbacks if f.carbon_acceptable == "yes"
    )
    
    return {
        "itinerary_id": itinerary_id,
        "total_feedback": len(feedbacks),
        "average_rating": avg_rating,
        "carbon_acceptable_percent": (
            carbon_acceptable_count / len(feedbacks) * 100
        )
    }
