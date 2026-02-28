"""
Initialization script for GreenPath backend.

Run this to set up the database and seed initial data.
"""

import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

from app.core.database import engine, Base, SessionLocal
from app.models import (
    User, UserPreference, Destination, POI, 
    Itinerary, Activity, VisitorEvent, DestinationMetrics, UserFeedback
)
from app.scripts.seed import seed_database


def init_db():
    """Initialize database schema and seed data."""
    print("🔧 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created")
    
    print("🌱 Seeding initial data...")
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    
    print("\n✅ Database initialization complete!")
    print("\nYou can now run: python app/main.py")


if __name__ == "__main__":
    init_db()
