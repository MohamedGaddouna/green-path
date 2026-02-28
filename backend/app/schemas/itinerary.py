from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class ActivityBase(BaseModel):
    poi_id: int
    day_number: int
    scheduled_time: str


class ActivityResponse(ActivityBase):
    id: int
    carbon_cost: float
    cost_estimate: Optional[float]
    notes: Optional[str]

    class Config:
        from_attributes = True


class ItineraryRequest(BaseModel):
    destination_id: int
    duration_days: int
    start_date: datetime
    interests: Optional[List[str]] = None
    budget_max: Optional[float] = None
    avoid_crowds: bool = True
    carbon_optimized: bool = True


class ItineraryResponse(BaseModel):
    id: int
    user_id: int
    destination_id: int
    title: str
    duration_days: int
    start_date: datetime
    end_date: datetime
    total_carbon_estimate: float
    sustainability_score: float
    budget_estimate: float
    activities: List[ActivityResponse]
    is_saved: bool
    created_at: datetime

    class Config:
        from_attributes = True


class ItinerarySuggestion(BaseModel):
    """Alternative suggestion for avoiding crowds."""
    poi_id: int
    poi_name: str
    original_time: str
    suggested_time: str
    reason: str
    carbon_difference: float
