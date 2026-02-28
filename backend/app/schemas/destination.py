from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class POIBase(BaseModel):
    name: str
    category: str
    description: str
    latitude: float
    longitude: float
    entrance_fee: Optional[float] = None
    is_heritage_site: bool = False


class POIResponse(POIBase):
    id: int
    destination_id: int
    average_visit_duration_minutes: int
    carbon_cost: float
    current_occupancy: int
    max_capacity: int
    accessibility_rating: float
    has_ar_guide: bool
    created_at: datetime

    class Config:
        from_attributes = True


class DestinationBase(BaseModel):
    name: str
    country: str
    region: str
    latitude: float
    longitude: float
    description: str


class DestinationResponse(DestinationBase):
    id: int
    daily_capacity: int
    current_visitors: int
    crowding_level: str
    carbon_intensity: float
    overtourism_risk: float
    heritage_sites_count: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class DestinationHeatmap(BaseModel):
    destination_id: int
    hourly_visitors: List[int]  # 24 hours
    current_occupancy_percent: float
    crowding_level: str
    estimated_peak_time: str
    recommendation: str
