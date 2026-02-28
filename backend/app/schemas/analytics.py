from pydantic import BaseModel
from typing import Optional


class UserFeedbackCreate(BaseModel):
    itinerary_id: Optional[int] = None
    poi_id: Optional[int] = None
    rating: int  # 1-5
    carbon_acceptable: str  # yes, no, neutral
    would_recommend: str  # yes, no
    comments: Optional[str] = None


class UserFeedbackResponse(UserFeedbackCreate):
    id: int

    class Config:
        from_attributes = True


class DestinationForecast(BaseModel):
    destination_id: int
    forecast_days: int
    predicted_visitors: list[int]
    crowding_prediction: list[str]
    recommended_soft_controls: list[str]
