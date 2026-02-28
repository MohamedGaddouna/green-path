import os
import json
from datetime import datetime
from sqlalchemy.orm import Session


# Sample destination data
SAMPLE_DESTINATIONS = [
    {
        "name": "Barcelona, Spain",
        "country": "Spain",
        "region": "Catalonia",
        "latitude": 41.3851,
        "longitude": 2.1734,
        "description": "Vibrant city blending modernist architecture, Mediterranean beaches, and rich Catalan culture.",
        "daily_capacity": 50000,
        "carbon_intensity": 1.2,
        "overtourism_risk": 0.8,
        "heritage_sites_count": 5
    },
    {
        "name": "Venice, Italy",
        "country": "Italy",
        "region": "Veneto",
        "latitude": 45.4408,
        "longitude": 12.3155,
        "description": "Historic city of canals, bridges, and Byzantine architecture on the Adriatic Sea.",
        "daily_capacity": 25000,
        "carbon_intensity": 0.8,
        "overtourism_risk": 0.95,
        "heritage_sites_count": 8
    },
    {
        "name": "Kyoto, Japan",
        "country": "Japan",
        "region": "Kansai",
        "latitude": 35.0116,
        "longitude": 135.7681,
        "description": "Ancient capital with thousands of temples, traditional gardens, and preserved geisha districts.",
        "daily_capacity": 40000,
        "carbon_intensity": 0.6,
        "overtourism_risk": 0.7,
        "heritage_sites_count": 12
    },
]

# Sample POIs
SAMPLE_POIS = [
    {
        "destination_id": 1,
        "name": "Sagrada Familia",
        "category": "temple",
        "latitude": 41.4036,
        "longitude": 2.1744,
        "description": "Gaudí's architectural masterpiece and UNESCO World Heritage site.",
        "opening_hours": {"monday": "09:00-18:00", "tuesday": "09:00-18:00"},
        "average_visit_duration_minutes": 120,
        "carbon_cost": 0.15,
        "entrance_fee": 26.0,
        "is_heritage_site": True,
        "heritage_category": "UNESCO",
        "max_capacity": 8000,
        "accessibility_rating": 4.5,
        "has_ar_guide": True
    },
    {
        "destination_id": 1,
        "name": "Park Güell",
        "category": "park",
        "latitude": 41.4143,
        "longitude": 2.1528,
        "description": "Whimsical park designed by Gaudí with colorful mosaics and panoramic views.",
        "opening_hours": {"monday": "08:00-20:00"},
        "average_visit_duration_minutes": 90,
        "carbon_cost": 0.08,
        "entrance_fee": 14.0,
        "is_heritage_site": False,
        "max_capacity": 10000,
        "accessibility_rating": 3.0,
        "has_ar_guide": False
    },
    {
        "destination_id": 2,
        "name": "St. Basilica di San Marco",
        "category": "temple",
        "latitude": 45.4346,
        "longitude": 12.3369,
        "description": "Byzantine basilica with stunning golden mosaics in Venice's main square.",
        "opening_hours": {"monday": "09:30-17:00"},
        "average_visit_duration_minutes": 60,
        "carbon_cost": 0.12,
        "entrance_fee": 5.0,
        "is_heritage_site": True,
        "heritage_category": "UNESCO",
        "max_capacity": 3000,
        "accessibility_rating": 2.5,
        "has_ar_guide": True
    },
    {
        "destination_id": 3,
        "name": "Fushimi Inari Taisha",
        "category": "temple",
        "latitude": 34.8667,
        "longitude": 135.7667,
        "description": "Iconic shrine famous for thousands of vermillion torii gates on the mountainside.",
        "opening_hours": {"monday": "open"},
        "average_visit_duration_minutes": 90,
        "carbon_cost": 0.05,
        "entrance_fee": 0,
        "is_heritage_site": True,
        "heritage_category": "cultural",
        "max_capacity": 15000,
        "accessibility_rating": 2.0,
        "has_ar_guide": True
    }
]


def seed_database(db: Session):
    """Seed database with sample data."""
    from app.models import Destination, POI
    
    # Add destinations
    for dest_data in SAMPLE_DESTINATIONS:
        existing = db.query(Destination).filter(
            Destination.name == dest_data["name"]
        ).first()
        
        if not existing:
            destination = Destination(**dest_data)
            db.add(destination)
    
    db.commit()
    
    # Add POIs
    for poi_data in SAMPLE_POIS:
        existing = db.query(POI).filter(
            POI.name == poi_data["name"]
        ).first()
        
        if not existing:
            poi = POI(**poi_data)
            db.add(poi)
    
    db.commit()
    print("✓ Database seeded successfully")
