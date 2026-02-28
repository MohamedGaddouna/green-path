from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, Boolean, Text
from datetime import datetime
from app.core.database import Base


class Destination(Base):
    """Destination model for travel locations."""
    
    __tablename__ = "destinations"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    country = Column(String)
    region = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    description = Column(Text)
    
    # Capacity & crowding
    daily_capacity = Column(Integer)
    current_visitors = Column(Integer, default=0)
    crowding_level = Column(String, default="low")  # low, medium, high
    
    # Sustainability
    carbon_intensity = Column(Float, default=1.0)  # Relative to baseline
    overtourism_risk = Column(Float, default=0)  # 0-1 scale
    heritage_sites_count = Column(Integer, default=0)
    
    # Data
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class POI(Base):
    """Point of Interest model."""
    
    __tablename__ = "poi"
    
    id = Column(Integer, primary_key=True, index=True)
    destination_id = Column(Integer, ForeignKey("destinations.id"))
    name = Column(String, index=True)
    category = Column(String)  # e.g., museum, park, restaurant, temple
    latitude = Column(Float)
    longitude = Column(Float)
    description = Column(Text)
    opening_hours = Column(JSON)  # e.g., {"monday": "09:00-17:00"}
    average_visit_duration_minutes = Column(Integer)
    carbon_cost = Column(Float)  # kg CO2
    entrance_fee = Column(Float, nullable=True)
    is_heritage_site = Column(Boolean, default=False)
    heritage_category = Column(String, nullable=True)  # UNESCO, cultural, etc.
    current_occupancy = Column(Integer, default=0)
    max_capacity = Column(Integer)
    accessibility_rating = Column(Float)  # 0-5 stars
    # AR guide availability
    has_ar_guide = Column(Boolean, default=False)
    ar_guide_url = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
