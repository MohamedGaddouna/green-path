"""
Quick ML model examples for demonstration.

In production, these would use proper training data and validation.
"""

from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
import numpy as np


class ItineraryRecommendationModel:
    """ML model for personalized itinerary recommendations."""
    
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=5)
        self.scaler = StandardScaler()
        self._train_demo()
    
    def _train_demo(self):
        """Train on demo data."""
        # Demo training data
        X_demo = np.array([
            [5, 3000, 2, 1, 0.8],  # budget, carbon_pref, pace, interests, experience
            [8, 2000, 1, 3, 0.6],
            [3, 1000, 3, 2, 0.5],
        ])
        y_demo = np.array([85, 72, 60])  # satisfaction scores
        
        self.scaler.fit(X_demo)
        self.model.fit(self.scaler.transform(X_demo), y_demo)
    
    def predict_satisfaction(self, features):
        """Predict itinerary satisfaction score."""
        X = self.scaler.transform([features])
        return self.model.predict(X)[0]


class CarbonReductionModel:
    """Model for suggesting carbon reduction alternatives."""
    
    def __init__(self):
        self.transport_factors = {
            "flight": 0.255,
            "driving": 0.21,
            "bus": 0.089,
            "train": 0.041,
            "walking": 0,
            "cycling": 0
        }
    
    def suggest_alternatives(self, current_mode, distance_km):
        """Suggest lower-carbon alternatives."""
        current_carbon = self.transport_factors[current_mode] * distance_km
        
        alternatives = []
        for mode, factor in self.transport_factors.items():
            if mode != current_mode:
                carbon = factor * distance_km
                reduction = current_carbon - carbon
                if reduction > 0:
                    alternatives.append({
                        "mode": mode,
                        "carbon": carbon,
                        "reduction": reduction,
                        "reduction_percent": (reduction / current_carbon) * 100
                    })
        
        return sorted(alternatives, key=lambda x: x["reduction"], reverse=True)


# Singleton instances
itinerary_model = ItineraryRecommendationModel()
carbon_model = CarbonReductionModel()
