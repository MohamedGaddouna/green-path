from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, JSON, Text
from datetime import datetime
from app.core.database import Base


class User(Base):
    """User model for traveler profile."""
    
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Preferences
    interests = Column(JSON, default={})  # e.g., ["history", "nature", "food"]
    budget_min = Column(Float, nullable=True)
    budget_max = Column(Float, nullable=True)
    accessibility_needs = Column(Text, nullable=True)
    sustainability_priority = Column(Float, default=5)  # 1-10 scale
    pace = Column(String, default="moderate")  # slow, moderate, fast
    
    # Carbon tracking
    total_carbon_offset = Column(Float, default=0)
    total_trips = Column(Integer, default=0)


class UserPreference(Base):
    """Detailed user preferences for personalization."""
    
    __tablename__ = "user_preferences"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    preference_data = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
