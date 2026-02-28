from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, JSON, ForeignKey, Text
from datetime import datetime
from app.core.database import Base


class Itinerary(Base):
    """Itinerary model for multi-day travel plans."""
    
    __tablename__ = "itineraries"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    destination_id = Column(Integer, ForeignKey("destinations.id"))
    title = Column(String)
    description = Column(Text, nullable=True)
    duration_days = Column(Integer)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    total_carbon_estimate = Column(Float)
    sustainability_score = Column(Float)  # 0-100
    budget_estimate = Column(Float)
    activities = Column(JSON)  # List of POI IDs with times
    is_saved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Activity(Base):
    """Individual activities within an itinerary."""
    
    __tablename__ = "activities"
    
    id = Column(Integer, primary_key=True, index=True)
    itinerary_id = Column(Integer, ForeignKey("itineraries.id"))
    poi_id = Column(Integer, ForeignKey("poi.id"))
    day_number = Column(Integer)
    scheduled_time = Column(String)  # e.g., "09:00-11:00"
    carbon_cost = Column(Float)
    cost_estimate = Column(Float)
    notes = Column(Text, nullable=True)
