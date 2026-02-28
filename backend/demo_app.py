"""
GreenPath - Simplified Demo Version (SQLite)
Running backend for demonstration
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import json
from datetime import datetime, timedelta

app = FastAPI(
    title="GreenPath",
    description="AI-driven sustainable travel platform",
    version="0.1.0-demo",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory database for demo
users_db = {}
itineraries_db = {}
destinations_db = {
    1: {"id": 1, "name": "Tunis", "country": "Tunisia", "region": "Tunis", "daily_capacity": 35000, "current_visitors": 5200, "crowding_level": "low", "carbon_intensity": 0.7, "overtourism_risk": 0.4, "challenges": "Heat, dust, water scarcity", "activities": ["Bardo Museum", "Medina", "Carthage ruins", "Blue beach villages"]},
    2: {"id": 2, "name": "Sousse", "country": "Tunisia", "region": "Sousse", "daily_capacity": 30000, "current_visitors": 12800, "crowding_level": "medium", "carbon_intensity": 0.8, "overtourism_risk": 0.6, "challenges": "Beach crowding, heat, erosion", "activities": ["Ribat fortress", "UNESCO Medina", "Beach resorts", "Marina dining"]},
    3: {"id": 3, "name": "Djerba", "country": "Tunisia", "region": "Medenine", "daily_capacity": 25000, "current_visitors": 8900, "crowding_level": "medium", "carbon_intensity": 0.6, "overtourism_risk": 0.5, "challenges": "Extreme heat, island isolation", "activities": ["El Ghriba Synagogue", "Pottery village", "Beach lagoon", "Desert oasis"]},
    4: {"id": 4, "name": "Sfax", "country": "Tunisia", "region": "Sfax", "daily_capacity": 28000, "current_visitors": 4100, "crowding_level": "low", "carbon_intensity": 0.75, "overtourism_risk": 0.3, "challenges": "Port pollution, heat stress", "activities": ["Traditional medina", "Fish market", "Oil mill tours", "Coastal walks"]},
    5: {"id": 5, "name": "Bizerte", "country": "Tunisia", "region": "Bizerte", "daily_capacity": 32000, "current_visitors": 6500, "crowding_level": "low", "carbon_intensity": 0.65, "overtourism_risk": 0.35, "challenges": "Harbor congestion, seasonal storms", "activities": ["Medina fortress", "Beach promenade", "Port museums", "Kasbah views"]},
    6: {"id": 6, "name": "Kairouan", "country": "Tunisia", "region": "Kairouan", "daily_capacity": 20000, "current_visitors": 3800, "crowding_level": "low", "carbon_intensity": 0.55, "overtourism_risk": 0.2, "challenges": "Desert heat, water wells", "activities": ["Great Mosque", "Carpet bazaar", "Holy city tours", "Traditional weaving"]},
    7: {"id": 7, "name": "Hammamet", "country": "Tunisia", "region": "Nabeul", "daily_capacity": 40000, "current_visitors": 18000, "crowding_level": "high", "carbon_intensity": 0.85, "overtourism_risk": 0.75, "challenges": "Overcrowding, resource strain", "activities": ["Resort beaches", "Medina shopping", "Golf clubs", "Water sports"]},
    8: {"id": 8, "name": "Monastir", "country": "Tunisia", "region": "Monastir", "daily_capacity": 28000, "current_visitors": 7200, "crowding_level": "medium", "carbon_intensity": 0.7, "overtourism_risk": 0.45, "challenges": "Beach erosion, seasonal peaks", "activities": ["Ribat fortress", "Mausoleum visits", "Beach lounging", "Local crafts"]},
    9: {"id": 9, "name": "Mahdia", "country": "Tunisia", "region": "Mahdia", "daily_capacity": 22000, "current_visitors": 4500, "crowding_level": "low", "carbon_intensity": 0.6, "overtourism_risk": 0.25, "challenges": "Limited infrastructure", "activities": ["Medina charm", "Fortress walk", "Diving spots", "Fishing boats"]},
    10: {"id": 10, "name": "Tabarka", "country": "Tunisia", "region": "Jendouba", "daily_capacity": 18000, "current_visitors": 2900, "crowding_level": "low", "carbon_intensity": 0.5, "overtourism_risk": 0.15, "challenges": "Mountain access, seasonal weather", "activities": ["Cork forests", "Beach dive sites", "Hiking trails", "Mountain views"]},
}

pois_db = {
    1: {"id": 1, "destination_id": 1, "name": "Bardo Museum", "category": "museum", "carbon_cost": 0.08, "entrance_fee": 15},
    2: {"id": 2, "destination_id": 1, "name": "Medina of Tunis", "category": "history", "carbon_cost": 0.02, "entrance_fee": 0},
    3: {"id": 3, "destination_id": 1, "name": "Ez-Zitouna Mosque", "category": "temple", "carbon_cost": 0.01, "entrance_fee": 5},
    4: {"id": 4, "destination_id": 1, "name": "Carthage Ruins", "category": "history", "carbon_cost": 0.10, "entrance_fee": 12},
    5: {"id": 5, "destination_id": 1, "name": "Sidi Bou Said Beach", "category": "nature", "carbon_cost": 0.05, "entrance_fee": 0},
    6: {"id": 6, "destination_id": 1, "name": "La Marsa Palace", "category": "architecture", "carbon_cost": 0.12, "entrance_fee": 8},
    7: {"id": 7, "destination_id": 2, "name": "Ribat of Sousse", "category": "temple", "carbon_cost": 0.06, "entrance_fee": 10},
    8: {"id": 8, "destination_id": 2, "name": "Sousse Medina", "category": "history", "carbon_cost": 0.02, "entrance_fee": 0},
    9: {"id": 9, "destination_id": 2, "name": "Archaeological Museum", "category": "museum", "carbon_cost": 0.04, "entrance_fee": 8},
    10: {"id": 10, "destination_id": 2, "name": "Sousse Beach", "category": "nature", "carbon_cost": 0.03, "entrance_fee": 0},
    11: {"id": 11, "destination_id": 2, "name": "Port Marina", "category": "culture", "carbon_cost": 0.07, "entrance_fee": 0},
    12: {"id": 12, "destination_id": 2, "name": "Kasbah Skhira", "category": "history", "carbon_cost": 0.08, "entrance_fee": 6},
    13: {"id": 13, "destination_id": 3, "name": "El Ghriba Synagogue", "category": "temple", "carbon_cost": 0.05, "entrance_fee": 8},
    14: {"id": 14, "destination_id": 3, "name": "Djerba Beach", "category": "nature", "carbon_cost": 0.04, "entrance_fee": 0},
    15: {"id": 15, "destination_id": 3, "name": "Pottery Village", "category": "culture", "carbon_cost": 0.02, "entrance_fee": 3},
    16: {"id": 16, "destination_id": 3, "name": "Lagoon Wadis", "category": "nature", "carbon_cost": 0.03, "entrance_fee": 0},
    17: {"id": 17, "destination_id": 3, "name": "Ras Rmel Lighthouse", "category": "history", "carbon_cost": 0.06, "entrance_fee": 0},
    18: {"id": 18, "destination_id": 3, "name": "Date Palm Oasis", "category": "nature", "carbon_cost": 0.02, "entrance_fee": 0},
    19: {"id": 19, "destination_id": 4, "name": "Sfax Medina", "category": "history", "carbon_cost": 0.03, "entrance_fee": 0},
    20: {"id": 20, "destination_id": 4, "name": "Fish Market Tour", "category": "culture", "carbon_cost": 0.02, "entrance_fee": 5},
    21: {"id": 21, "destination_id": 4, "name": "Oil Mill Visit", "category": "culture", "carbon_cost": 0.06, "entrance_fee": 8},
    22: {"id": 22, "destination_id": 4, "name": "Coastal Beach Walk", "category": "nature", "carbon_cost": 0.02, "entrance_fee": 0},
    23: {"id": 23, "destination_id": 4, "name": "Archaeological Museum", "category": "museum", "carbon_cost": 0.04, "entrance_fee": 7},
    24: {"id": 24, "destination_id": 4, "name": "Traditional Dye Workshop", "category": "culture", "carbon_cost": 0.01, "entrance_fee": 4},
    25: {"id": 25, "destination_id": 5, "name": "Bizerte Medina", "category": "history", "carbon_cost": 0.02, "entrance_fee": 0},
    26: {"id": 26, "destination_id": 5, "name": "Spanish Fort", "category": "history", "carbon_cost": 0.04, "entrance_fee": 6},
    27: {"id": 27, "destination_id": 5, "name": "Harbor Promenade", "category": "nature", "carbon_cost": 0.02, "entrance_fee": 0},
    28: {"id": 28, "destination_id": 5, "name": "Naval Museum", "category": "museum", "carbon_cost": 0.05, "entrance_fee": 8},
    29: {"id": 29, "destination_id": 5, "name": "Beach Resort", "category": "nature", "carbon_cost": 0.03, "entrance_fee": 0},
    30: {"id": 30, "destination_id": 5, "name": "Kasbah View Point", "category": "architecture", "carbon_cost": 0.01, "entrance_fee": 0},
    31: {"id": 31, "destination_id": 6, "name": "Great Mosque", "category": "temple", "carbon_cost": 0.03, "entrance_fee": 10},
    32: {"id": 32, "destination_id": 6, "name": "Carpet Bazaar", "category": "culture", "carbon_cost": 0.01, "entrance_fee": 0},
    33: {"id": 33, "destination_id": 6, "name": "Holy City Tour", "category": "history", "carbon_cost": 0.02, "entrance_fee": 5},
    34: {"id": 34, "destination_id": 6, "name": "Weaving Workshop", "category": "culture", "carbon_cost": 0.01, "entrance_fee": 3},
    35: {"id": 35, "destination_id": 6, "name": "Desert Museum", "category": "museum", "carbon_cost": 0.04, "entrance_fee": 6},
    36: {"id": 36, "destination_id": 6, "name": "Water Well Site", "category": "history", "carbon_cost": 0.02, "entrance_fee": 0},
    37: {"id": 37, "destination_id": 7, "name": "Hammamet Beach", "category": "nature", "carbon_cost": 0.03, "entrance_fee": 0},
    38: {"id": 38, "destination_id": 7, "name": "Medina Souk", "category": "culture", "carbon_cost": 0.02, "entrance_fee": 0},
    39: {"id": 39, "destination_id": 7, "name": "Golf Course", "category": "culture", "carbon_cost": 0.10, "entrance_fee": 45},
    40: {"id": 40, "destination_id": 7, "name": "Water Sports Center", "category": "culture", "carbon_cost": 0.08, "entrance_fee": 30},
    41: {"id": 41, "destination_id": 7, "name": "Resort Spa", "category": "culture", "carbon_cost": 0.05, "entrance_fee": 25},
    42: {"id": 42, "destination_id": 7, "name": "Marina Dining", "category": "culture", "carbon_cost": 0.04, "entrance_fee": 20},
    43: {"id": 43, "destination_id": 8, "name": "Monastir Ribat", "category": "temple", "carbon_cost": 0.05, "entrance_fee": 8},
    44: {"id": 44, "destination_id": 8, "name": "Presidential Mausoleum", "category": "architecture", "carbon_cost": 0.03, "entrance_fee": 6},
    45: {"id": 45, "destination_id": 8, "name": "Beach Lounging", "category": "nature", "carbon_cost": 0.02, "entrance_fee": 0},
    46: {"id": 46, "destination_id": 8, "name": "Local Market", "category": "culture", "carbon_cost": 0.01, "entrance_fee": 0},
    47: {"id": 47, "destination_id": 8, "name": "Ceramic Workshop", "category": "culture", "carbon_cost": 0.02, "entrance_fee": 3},
    48: {"id": 48, "destination_id": 8, "name": "Coastal Museum", "category": "museum", "carbon_cost": 0.04, "entrance_fee": 5},
    49: {"id": 49, "destination_id": 9, "name": "Mahdia Medina", "category": "history", "carbon_cost": 0.02, "entrance_fee": 0},
    50: {"id": 50, "destination_id": 9, "name": "Fortress Walk", "category": "history", "carbon_cost": 0.03, "entrance_fee": 4},
    51: {"id": 51, "destination_id": 9, "name": "Dive Center", "category": "culture", "carbon_cost": 0.12, "entrance_fee": 50},
    52: {"id": 52, "destination_id": 9, "name": "Fishing Harbor", "category": "nature", "carbon_cost": 0.01, "entrance_fee": 0},
    53: {"id": 53, "destination_id": 9, "name": "Beach Resort", "category": "nature", "carbon_cost": 0.02, "entrance_fee": 0},
    54: {"id": 54, "destination_id": 9, "name": "Local Crafts", "category": "culture", "carbon_cost": 0.01, "entrance_fee": 5},
    55: {"id": 55, "destination_id": 10, "name": "Cork Forest Hike", "category": "nature", "carbon_cost": 0.04, "entrance_fee": 0},
    56: {"id": 56, "destination_id": 10, "name": "Beach Dive Site", "category": "culture", "carbon_cost": 0.15, "entrance_fee": 60},
    57: {"id": 57, "destination_id": 10, "name": "Mountain Trail", "category": "nature", "carbon_cost": 0.03, "entrance_fee": 0},
    58: {"id": 58, "destination_id": 10, "name": "Scenic Viewpoint", "category": "nature", "carbon_cost": 0.02, "entrance_fee": 0},
    59: {"id": 59, "destination_id": 10, "name": "Local Beach Bar", "category": "culture", "carbon_cost": 0.03, "entrance_fee": 10},
    60: {"id": 60, "destination_id": 10, "name": "Forest Camping", "category": "culture", "carbon_cost": 0.05, "entrance_fee": 15},
}

next_user_id = 1
next_itinerary_id = 1


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy ✓", "version": "0.1.0-demo"}


@app.get("/")
def root():
    """Root endpoint."""
    return {
        "application": "GreenPath Demo",
        "version": "0.1.0",
        "status": "🟢 Running",
        "docs": "/api/docs",
        "features": [
            "✓ User Registration",
            "✓ Itinerary Generation",
            "✓ Destination Analytics",
            "✓ Carbon Tracking",
            "✓ Real-time Heatmaps"
        ]
    }


# USER ENDPOINTS
@app.post("/api/v1/user/register")
def register(email: str, username: str, password: str, full_name: str = None):
    """Register a new user."""
    global next_user_id
    
    if email in [u["email"] for u in users_db.values()]:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user = {
        "id": next_user_id,
        "email": email,
        "username": username,
        "full_name": full_name,
        "is_active": True,
        "interests": [],
        "sustainability_priority": 5,
        "total_carbon_offset": 0
    }
    users_db[next_user_id] = user
    next_user_id += 1
    return user


@app.post("/api/v1/user/onboard/{user_id}")
def onboard_user(user_id: int, interests: str = "", pace: str = "moderate", sustainability_priority: int = 5):
    """Onboard user with preferences."""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Parse interests from comma-separated string
    interests_list = [i.strip() for i in interests.split(",") if i.strip()] if interests else ["history"]
    
    users_db[user_id]["interests"] = interests_list
    users_db[user_id]["pace"] = pace
    users_db[user_id]["sustainability_priority"] = sustainability_priority
    return users_db[user_id]


@app.get("/api/v1/user/{user_id}")
def get_user(user_id: int):
    """Get user details."""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]


# ITINERARY ENDPOINTS
@app.post("/api/v1/itinerary/generate")
def generate_itinerary(user_id: int, destination_id: int, duration_days: int, 
                       start_date: str = None, avoid_crowds: bool = True, carbon_optimized: bool = True):
    """Generate personalized itinerary."""
    global next_itinerary_id
    
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    if destination_id not in destinations_db:
        raise HTTPException(status_code=404, detail="Destination not found")
    
    # AI-generated itinerary
    selected_pois = [p for p in pois_db.values() if p["destination_id"] == destination_id]
    total_carbon = sum(p["carbon_cost"] for p in selected_pois)
    
    itinerary = {
        "id": next_itinerary_id,
        "user_id": user_id,
        "destination_id": destination_id,
        "title": f"{duration_days}-Day {destinations_db[destination_id]['name']} Adventure",
        "total_carbon_estimate": round(total_carbon * 1.2, 2),
        "sustainability_score": 78.5 if carbon_optimized else 65.0,
        "budget_estimate": sum(p.get("entrance_fee", 0) for p in selected_pois) * duration_days,
        "activities": [
            {
                "poi_id": p["id"],
                "poi_name": p["name"],
                "day_number": (i % duration_days) + 1,
                "scheduled_time": f"{9 + (i % 3) * 3:02d}:00-{11 + (i % 3) * 3:02d}:00",
                "carbon_cost": p["carbon_cost"],
                "cost_estimate": p.get("entrance_fee", 0)
            }
            for i, p in enumerate(selected_pois)
        ]
    }
    
    itineraries_db[next_itinerary_id] = itinerary
    next_itinerary_id += 1
    return itinerary


@app.get("/api/v1/itinerary/{itinerary_id}")
def get_itinerary(itinerary_id: int):
    """Get itinerary details."""
    if itinerary_id not in itineraries_db:
        raise HTTPException(status_code=404, detail="Itinerary not found")
    return itineraries_db[itinerary_id]


@app.post("/api/v1/itinerary/{itinerary_id}/suggestions")
def get_crowding_suggestions(itinerary_id: int):
    """Get real-time suggestions to avoid crowds."""
    if itinerary_id not in itineraries_db:
        raise HTTPException(status_code=404, detail="Itinerary not found")
    
    return {
        "suggestions": [
            {
                "poi_name": "Sagrada Familia",
                "original_time": "09:00-11:00",
                "suggested_time": "18:00-19:30",
                "reason": "Lower crowds at evening hours",
                "carbon_difference": -0.02
            }
        ]
    }


# DESTINATION ENDPOINTS
@app.get("/api/v1/destination/{destination_id}")
def get_destination(destination_id: int):
    """Get destination details."""
    if destination_id not in destinations_db:
        raise HTTPException(status_code=404, detail="Destination not found")
    return destinations_db[destination_id]


@app.get("/api/v1/destination/poi/list/{destination_id}")
def get_destination_pois(destination_id: int):
    """Get all POIs for a destination."""
    return [p for p in pois_db.values() if p["destination_id"] == destination_id]


@app.get("/api/v1/destination/{destination_id}/heatmap")
def get_heatmap(destination_id: int):
    """Get real-time visitor density heatmap."""
    if destination_id not in destinations_db:
        raise HTTPException(status_code=404, detail="Destination not found")
    
    import random
    hourly_visitors = [random.randint(100, 1000) for _ in range(24)]
    dest = destinations_db[destination_id]
    
    return {
        "destination_id": destination_id,
        "hourly_visitors": hourly_visitors,
        "current_occupancy_percent": (dest["current_visitors"] / dest["daily_capacity"]) * 100,
        "crowding_level": dest["crowding_level"],
        "total_visitors": dest["current_visitors"]
    }


@app.get("/api/v1/destination/{destination_id}/forecast")
def get_destination_forecast(destination_id: int, days: int = 7):
    """Get visitor forecast for next N days."""
    if destination_id not in destinations_db:
        raise HTTPException(status_code=404, detail="Destination not found")
    
    import random
    dest = destinations_db[destination_id]
    forecast_visitors = [random.randint(int(dest["daily_capacity"] * 0.4), int(dest["daily_capacity"] * 0.8)) for _ in range(days)]
    
    return {
        "destination_id": destination_id,
        "forecast_days": days,
        "predicted_visitors": forecast_visitors,
        "soft_controls": [
            "Day 1: Promote discounts for off-peak visit",
            "Day 3: Implement timed entry tickets",
            "Day 5: Increase staff for crowd management"
        ]
    }


# FEEDBACK ENDPOINTS
@app.post("/api/v1/feedback/")
def submit_feedback(user_id: int, itinerary_id: int = None, rating: int = 5, 
                   carbon_acceptable: str = "yes", would_recommend: str = "yes"):
    """Submit user feedback."""
    return {
        "id": int(datetime.now().timestamp()),
        "user_id": user_id,
        "rating": rating,
        "carbon_acceptable": carbon_acceptable,
        "would_recommend": would_recommend,
        "message": "✓ Feedback recorded! Thank you for helping us improve."
    }


if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🟢 GreenPath API Server Starting...")
    print("="*60)
    print("📍 Backend: http://localhost:8001")
    print("📚 API Docs: http://localhost:8001/api/docs")
    print("🌐 Status: http://localhost:8001/health")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8001)
