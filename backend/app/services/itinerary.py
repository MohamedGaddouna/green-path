import numpy as np
from typing import List
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models import Itinerary, Activity, POI, UserFeedback
from app.schemas import ItineraryRequest, ActivityResponse


class ItineraryService:
    """Service for generating and managing itineraries."""
    
    @staticmethod
    def calculate_carbon_cost(
        activities: List[dict],
        transportation_type: str = "public_transit"
    ) -> float:
        """Calculate total carbon cost for activities."""
        carbon_multiplier = {
            "walking": 0,
            "public_transit": 0.1,
            "bicycle": 0,
            "car": 0.5
        }
        
        multiplier = carbon_multiplier.get(transportation_type, 0.1)
        # Base carbon + activity carbon + transport carbon
        total = sum(activity.get("carbon_cost", 0.05) for activity in activities)
        total += len(activities) * multiplier * 0.5
        return round(total, 2)
    
    @staticmethod
    def calculate_sustainability_score(
        carbon_estimate: float,
        heritage_sites: int,
        crowding_avoided: bool,
        local_experiences: int
    ) -> float:
        """Calculate sustainability score 0-100."""
        # Lower carbon = higher score
        carbon_score = max(0, 100 - (carbon_estimate * 10))
        heritage_score = min(30, heritage_sites * 10)
        crowding_bonus = 20 if crowding_avoided else 0
        local_bonus = min(20, local_experiences * 5)
        
        score = (carbon_score * 0.4 + heritage_score * 0.2 + 
                crowding_bonus * 0.2 + local_bonus * 0.2)
        return round(min(100, max(0, score)), 1)
    
    @staticmethod
    def generate_itinerary(
        user_id: int,
        destination_id: int,
        duration_days: int,
        start_date: datetime,
        db: Session,
        avoid_crowds: bool = True,
        interests: List[str] = None
    ) -> dict:
        """Generate personalized itinerary."""
        from app.models import POI
        
        # Fetch POIs matching interests
        pois = db.query(POI).filter(
            POI.destination_id == destination_id
        ).all()
        
        if not pois:
            return {"error": "No POIs found for destination"}
        
        # Filter by interests if provided
        if interests:
            filtered_pois = [p for p in pois if p.category in interests]
            pois = filtered_pois if filtered_pois else pois[:10]
        
        # Select diverse POIs
        selected_pois = np.random.choice(
            pois, 
            size=min(duration_days * 3, len(pois)),
            replace=False
        ).tolist()
        
        activities = []
        total_carbon = 0
        heritage_count = 0
        
        for day in range(1, duration_days + 1):
            day_start = start_date + timedelta(days=day - 1)
            
            # Distribute POIs across days
            daily_pois = selected_pois[
                (day - 1) * 3 : day * 3
            ]
            
            for idx, poi in enumerate(daily_pois):
                time = f"{9 + idx * 3:02d}:00-{9 + idx * 3 + 2:02d}:00"
                
                activity = {
                    "poi_id": poi.id,
                    "day_number": day,
                    "scheduled_time": time,
                    "carbon_cost": poi.carbon_cost,
                    "cost_estimate": poi.entrance_fee or 0
                }
                activities.append(activity)
                total_carbon += poi.carbon_cost
                
                if poi.is_heritage_site:
                    heritage_count += 1
        
        sustainability_score = ItineraryService.calculate_sustainability_score(
            total_carbon, heritage_count, avoid_crowds, len(activities)
        )
        
        return {
            "title": f"{duration_days}-Day Adventure",
            "activities": activities,
            "total_carbon_estimate": total_carbon,
            "sustainability_score": sustainability_score,
            "budget_estimate": sum(a.get("cost_estimate", 0) for a in activities),
            "heritage_sites": heritage_count
        }


class CarbonCalculationService:
    """Service for calculating and tracking carbon emissions."""
    
    CARBON_FACTORS = {
        "flight": 0.255,  # kg CO2 per km
        "car": 0.21,
        "bus": 0.089,
        "train": 0.041,
        "walking": 0,
        "bicycle": 0
    }
    
    @staticmethod
    def calculate_transport_carbon(
        distance_km: float,
        transport_mode: str
    ) -> float:
        """Calculate carbon for transportation."""
        factor = CarbonCalculationService.CARBON_FACTORS.get(transport_mode, 0.1)
        return round(distance_km * factor, 2)
    
    @staticmethod
    def calculate_activity_carbon(
        poi_category: str,
        duration_minutes: int = 60
    ) -> float:
        """Estimate carbon for an activity."""
        # Simplified estimates
        category_carbon = {
            "museum": 0.02,
            "park": 0.00,
            "restaurant": 0.15,
            "temple": 0.01,
            "hiking": 0.00,
            "water_sports": 0.10
        }
        base = category_carbon.get(poi_category, 0.05)
        # Scale by duration
        return round(base * (duration_minutes / 60), 2)


class DestinationService:
    """Service for destination management and forecasting."""
    
    @staticmethod
    def update_heatmap(
        destination_id: int,
        db: Session
    ) -> dict:
        """Update real-time visitor heatmap."""
        from app.models import VisitorEvent, Destination
        
        destination = db.query(Destination).filter(
            Destination.id == destination_id
        ).first()
        
        if not destination:
            return {"error": "Destination not found"}
        
        # Get 24-hour events
        now = datetime.utcnow()
        start_time = now - timedelta(hours=24)
        
        hourly_visitors = [0] * 24
        events = db.query(VisitorEvent).filter(
            VisitorEvent.destination_id == destination_id,
            VisitorEvent.timestamp >= start_time
        ).all()
        
        for event in events:
            hour = event.timestamp.hour
            hourly_visitors[hour] += 1
        
        total = sum(hourly_visitors)
        occupancy_percent = (total / destination.daily_capacity * 100) if destination.daily_capacity else 0
        
        # Determine crowding level
        if occupancy_percent < 30:
            crowding = "low"
        elif occupancy_percent < 70:
            crowding = "medium"
        else:
            crowding = "high"
        
        return {
            "destination_id": destination_id,
            "hourly_visitors": hourly_visitors,
            "total_visitors": total,
            "current_occupancy_percent": round(occupancy_percent, 1),
            "crowding_level": crowding,
            "forecast": DestinationService.forecast_next_hours(hourly_visitors)
        }
    
    @staticmethod
    def forecast_next_hours(hourly_data: List[int], hours_ahead: int = 6) -> dict:
        """Simple forecast for next N hours."""
        if not hourly_data:
            return {"forecast": [0] * hours_ahead, "confidence": 0}
        
        avg = np.mean(hourly_data[-6:]) if len(hourly_data) >= 6 else np.mean(hourly_data)
        forecast = [int(avg * (1 + np.random.uniform(-0.2, 0.2))) for _ in range(hours_ahead)]
        
        return {
            "forecast": forecast,
            "confidence": 0.65
        }
