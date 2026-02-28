from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from app.core.database import get_db
from app.models import Itinerary, Activity, POI, Destination
from app.schemas import ItineraryRequest, ItineraryResponse, ItinerarySuggestion
from app.services import ItineraryService

router = APIRouter(prefix="/api/v1/itinerary", tags=["itineraries"])


@router.post("/generate", response_model=dict)
def generate_itinerary(
    user_id: int,
    request: ItineraryRequest,
    db: Session = Depends(get_db)
):
    """Generate personalized itinerary for user."""
    itinerary_data = ItineraryService.generate_itinerary(
        user_id=user_id,
        destination_id=request.destination_id,
        duration_days=request.duration_days,
        start_date=request.start_date,
        db=db,
        avoid_crowds=request.avoid_crowds,
        interests=request.interests
    )
    
    if "error" in itinerary_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=itinerary_data["error"]
        )
    
    # Save itinerary to database
    itinerary = Itinerary(
        user_id=user_id,
        destination_id=request.destination_id,
        title=itinerary_data["title"],
        duration_days=request.duration_days,
        start_date=request.start_date,
        end_date=request.start_date + \
            __import__("datetime").timedelta(days=request.duration_days),
        total_carbon_estimate=itinerary_data["total_carbon_estimate"],
        sustainability_score=itinerary_data["sustainability_score"],
        budget_estimate=itinerary_data["budget_estimate"],
        activities=itinerary_data["activities"]
    )
    
    db.add(itinerary)
    db.commit()
    db.refresh(itinerary)
    
    return {
        "id": itinerary.id,
        "user_id": user_id,
        "title": itinerary_data["title"],
        "total_carbon_estimate": itinerary_data["total_carbon_estimate"],
        "sustainability_score": itinerary_data["sustainability_score"],
        "budget_estimate": itinerary_data["budget_estimate"],
        "activities": itinerary_data["activities"],
        "heritage_sites": itinerary_data["heritage_sites"]
    }


@router.get("/{itinerary_id}", response_model=dict)
def get_itinerary(itinerary_id: int, db: Session = Depends(get_db)):
    """Get itinerary details."""
    itinerary = db.query(Itinerary).filter(
        Itinerary.id == itinerary_id
    ).first()
    
    if not itinerary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Itinerary not found"
        )
    
    return {
        "id": itinerary.id,
        "title": itinerary.title,
        "duration_days": itinerary.duration_days,
        "total_carbon_estimate": itinerary.total_carbon_estimate,
        "sustainability_score": itinerary.sustainability_score,
        "budget_estimate": itinerary.budget_estimate,
        "activities": itinerary.activities
    }


@router.post("/{itinerary_id}/suggestions")
def get_crowding_suggestions(
    itinerary_id: int,
    db: Session = Depends(get_db)
) -> list[ItinerarySuggestion]:
    """Get real-time suggestions to avoid crowds."""
    itinerary = db.query(Itinerary).filter(
        Itinerary.id == itinerary_id
    ).first()
    
    if not itinerary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Itinerary not found"
        )
    
    suggestions = []
    
    # Simple suggestion logic
    for activity in itinerary.activities:
        poi = db.query(POI).filter(POI.id == activity["poi_id"]).first()
        if poi and poi.current_occupancy > poi.max_capacity * 0.7:
            suggestion = ItinerarySuggestion(
                poi_id=poi.id,
                poi_name=poi.name,
                original_time=activity["scheduled_time"],
                suggested_time="18:00-19:30",  # Evening alternative
                reason="Lower crowd at evening hours",
                carbon_difference=-0.02
            )
            suggestions.append(suggestion)
    
    return suggestions


@router.post("/{itinerary_id}/save")
def save_itinerary(itinerary_id: int, db: Session = Depends(get_db)):
    """Save itinerary for later."""
    itinerary = db.query(Itinerary).filter(
        Itinerary.id == itinerary_id
    ).first()
    
    if not itinerary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Itinerary not found"
        )
    
    itinerary.is_saved = True
    db.commit()
    
    return {"message": "Itinerary saved successfully"}
