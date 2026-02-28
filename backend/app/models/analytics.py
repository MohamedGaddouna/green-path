from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey
from datetime import datetime
from app.core.database import Base


class VisitorEvent(Base):
    """Anonymized visitor event tracking."""
    
    __tablename__ = "visitor_events"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=True)  # Optional, may be anonymized
    destination_id = Column(Integer, ForeignKey("destinations.id"))
    poi_id = Column(Integer, ForeignKey("poi.id"), nullable=True)
    event_type = Column(String)  # view, visit, book, check_in
    duration_seconds = Column(Integer, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    metadata = Column(JSON, nullable=True)


class DestinationMetrics(Base):
    """Aggregated destination metrics."""
    
    __tablename__ = "destination_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    destination_id = Column(Integer, ForeignKey("destinations.id"))
    date = Column(DateTime, index=True)
    hourly_visitors = Column(JSON)  # 24-hour breakdown
    total_visitors = Column(Integer)
    avg_carbon_per_visitor = Column(Float)
    avg_satisfaction_score = Column(Float)
    avg_dwell_time_minutes = Column(Float)
    peak_hours = Column(JSON)


class UserFeedback(Base):
    """User feedback for model training."""
    
    __tablename__ = "user_feedback"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    itinerary_id = Column(Integer, ForeignKey("itineraries.id"), nullable=True)
    poi_id = Column(Integer, ForeignKey("poi.id"), nullable=True)
    rating = Column(Integer)  # 1-5 stars
    carbon_acceptable = Column(String)  # yes, no, neutral
    would_recommend = Column(String)  # yes, no
    comments = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
