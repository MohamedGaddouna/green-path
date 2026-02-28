"""
Data Pipeline for ML Model Training

Handles data collection, preprocessing, and preparation for:
- Itinerary personalization models
- Visitor forecasting
- Carbon impact estimation
- Crowding prediction
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
from sqlalchemy.orm import Session


class DataPipeline:
    """Main data pipeline for feature engineering and model preparation."""
    
    @staticmethod
    def extract_user_features(db: Session, user_id: int) -> Dict:
        """Extract user features for personalization model."""
        from app.models import User, UserFeedback, Itinerary
        
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return {}
        
        # Get user feedback history
        feedbacks = db.query(UserFeedback).filter(
            UserFeedback.user_id == user_id
        ).all()
        
        avg_rating = np.mean([f.rating for f in feedbacks]) if feedbacks else 3.0
        carbon_acceptance_rate = sum(
            1 for f in feedbacks if f.carbon_acceptable == "yes"
        ) / len(feedbacks) if feedbacks else 0.5
        
        return {
            "user_id": user_id,
            "interests": user.interests,
            "pace": user.pace,
            "sustainability_priority": user.sustainability_priority,
            "budget_range": (user.budget_min, user.budget_max),
            "avg_satisfaction": avg_rating,
            "carbon_acceptance_rate": carbon_acceptance_rate,
            "total_trips": user.total_trips
        }
    
    @staticmethod
    def extract_poi_features(db: Session, poi_id: int) -> Dict:
        """Extract POI features for recommendation."""
        from app.models import POI, VisitorEvent
        
        poi = db.query(POI).filter(POI.id == poi_id).first()
        if not poi:
            return {}
        
        # Recent visitor sentiment
        recent_events = db.query(VisitorEvent).filter(
            VisitorEvent.poi_id == poi_id,
            VisitorEvent.timestamp >= datetime.utcnow() - timedelta(days=7)
        ).all()
        
        return {
            "poi_id": poi_id,
            "name": poi.name,
            "category": poi.category,
            "carbon_cost": poi.carbon_cost,
            "current_occupancy": poi.current_occupancy,
            "max_capacity": poi.max_capacity,
            "occupancy_rate": poi.current_occupancy / poi.max_capacity,
            "is_heritage_site": poi.is_heritage_site,
            "recent_visitor_count": len(recent_events),
            "accessibility_rating": poi.accessibility_rating
        }
    
    @staticmethod
    def prepare_forecasting_data(
        db: Session,
        destination_id: int,
        lookback_days: int = 30
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare time series data for visitor forecasting."""
        from app.models import VisitorEvent
        
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=lookback_days)
        
        # Aggregate daily visitor counts
        events = db.query(VisitorEvent).filter(
            VisitorEvent.destination_id == destination_id,
            VisitorEvent.timestamp >= start_date,
            VisitorEvent.timestamp <= end_date
        ).all()
        
        daily_counts = {}
        for event in events:
            date = event.timestamp.date()
            daily_counts[date] = daily_counts.get(date, 0) + 1
        
        # Create time series
        dates = sorted(daily_counts.keys())
        values = [daily_counts[d] for d in dates]
        
        X = np.arange(len(values)).reshape(-1, 1)
        y = np.array(values)
        
        return X, y
    
    @staticmethod
    def calculate_carbon_features(
        itinerary_activities: List[Dict],
        transportation_mode: str = "public_transit"
    ) -> Dict:
        """Calculate carbon-related features."""
        from app.services import CarbonCalculationService
        
        total_carbon = sum(a.get("carbon_cost", 0) for a in itinerary_activities)
        
        # Add transportation carbon
        transport_carbon = CarbonCalculationService.calculate_transport_carbon(
            distance_km=15,  # Average inter-POI distance
            transport_mode=transportation_mode
        )
        
        total_with_transport = total_carbon + (len(itinerary_activities) - 1) * transport_carbon
        
        return {
            "activity_carbon": total_carbon,
            "transport_carbon": transport_carbon * (len(itinerary_activities) - 1),
            "total_carbon": total_with_transport,
            "carbon_per_activity": total_with_transport / len(itinerary_activities) if itinerary_activities else 0,
            "transport_mode_emissions_factor": {
                "flight": 0.255,
                "car": 0.21,
                "bus": 0.089,
                "train": 0.041,
                "walking": 0,
                "bicycle": 0
            }[transportation_mode]
        }


class VisitorForecaster:
    """Predicts visitor numbers using historical data."""
    
    @staticmethod
    def forecast_daily_visitors(
        historical_data: List[int],
        days_ahead: int = 7
    ) -> List[int]:
        """Simple exponential smoothing forecast."""
        if not historical_data:
            return [0] * days_ahead
        
        alpha = 0.3  # Smoothing factor
        forecast = []
        
        # Initialize with last value
        level = historical_data[-1]
        
        for _ in range(days_ahead):
            forecast.append(int(level))
            # Update level based on trend
            trend = (historical_data[-1] - historical_data[0]) / len(historical_data)
            level = alpha * historical_data[-1] + (1 - alpha) * (level + trend)
        
        return forecast
    
    @staticmethod
    def predict_crowding_level(occupancy_rate: float) -> str:
        """Predict crowding level from occupancy rate."""
        if occupancy_rate < 0.3:
            return "low"
        elif occupancy_rate < 0.7:
            return "medium"
        else:
            return "high"


class ModelTrainingPipeline:
    """Pipeline for training ML models on collected data."""
    
    @staticmethod
    def prepare_personalization_dataset(db: Session) -> pd.DataFrame:
        """Prepare dataset for personalization model."""
        from app.models import User, UserFeedback
        
        users = db.query(User).all()
        data = []
        
        for user in users:
            features = DataPipeline.extract_user_features(db, user.id)
            data.append(features)
        
        return pd.DataFrame(data)
    
    @staticmethod
    def evaluate_model_performance(predictions: List, actuals: List) -> Dict:
        """Evaluate model performance metrics."""
        mae = np.mean(np.abs(np.array(predictions) - np.array(actuals)))
        rmse = np.sqrt(np.mean((np.array(predictions) - np.array(actuals)) ** 2))
        
        return {
            "mae": mae,
            "rmse": rmse,
            "mape": np.mean(np.abs((np.array(actuals) - np.array(predictions)) / np.array(actuals)))
        }
