from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.core.database import get_db
from app.models import Destination, POI, VisitorEvent
from app.schemas import DestinationResponse, POIResponse, DestinationHeatmap
from app.services import DestinationService

router = APIRouter(prefix="/api/v1/destination", tags=["destinations"])


@router.get("/{destination_id}", response_model=DestinationResponse)
def get_destination(destination_id: int, db: Session = Depends(get_db)):
    """Get destination details."""
    destination = db.query(Destination).filter(
        Destination.id == destination_id
    ).first()
    
    if not destination:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Destination not found"
        )
    
    return destination


@router.get("/poi/list/{destination_id}")
def get_destination_pois(
    destination_id: int,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
) -> list[POIResponse]:
    """Get all POIs for a destination."""
    query = db.query(POI).filter(POI.destination_id == destination_id)
    
    if category:
        query = query.filter(POI.category == category)
    
    pois = query.all()
    return pois


@router.get("/poi/{poi_id}", response_model=POIResponse)
def get_poi(poi_id: int, db: Session = Depends(get_db)):
    """Get POI details."""
    poi = db.query(POI).filter(POI.id == poi_id).first()
    
    if not poi:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="POI not found"
        )
    
    return poi


@router.get("/{destination_id}/heatmap")
def get_heatmap(
    destination_id: int,
    time_range: str = Query("24h", regex="^(1h|6h|24h)$"),
    db: Session = Depends(get_db)
) -> DestinationHeatmap:
    """Get real-time visitor density heatmap."""
    heatmap = DestinationService.update_heatmap(destination_id, db)
    
    if "error" in heatmap:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=heatmap["error"]
        )
    
    return heatmap


@router.post("/{destination_id}/visitor-event")
def log_visitor_event(
    destination_id: int,
    event_type: str,
    poi_id: Optional[int] = None,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Log visitor event (for analytics)."""
    event = VisitorEvent(
        user_id=user_id,
        destination_id=destination_id,
        poi_id=poi_id,
        event_type=event_type
    )
    db.add(event)
    db.commit()
    
    return {"message": "Event logged successfully"}


@router.get("/{destination_id}/forecast")
def get_destination_forecast(
    destination_id: int,
    days: int = Query(7, ge=1, le=30),
    db: Session = Depends(get_db)
):
    """Get visitor forecast for next N days."""
    destination = db.query(Destination).filter(
        Destination.id == destination_id
    ).first()
    
    if not destination:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Destination not found"
        )
    
    # Generate forecast
    import numpy as np
    forecast_visitors = [
        int(destination.daily_capacity * (0.4 + np.random.uniform(0, 0.5)))
        for _ in range(days)
    ]
    
    soft_controls = []
    for idx, count in enumerate(forecast_visitors):
        if count < destination.daily_capacity * 0.3:
            soft_controls.append(f"Day {idx+1}: Promote discounts for off-peak visit")
        elif count > destination.daily_capacity * 0.8:
            soft_controls.append(f"Day {idx+1}: Implement timed entry tickets")
    
    return {
        "destination_id": destination_id,
        "forecast_days": days,
        "predicted_visitors": forecast_visitors,
        "soft_controls": soft_controls
    }
