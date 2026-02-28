"""
GreenPath - test data initialization
"""

# Sample test scenarios

SAMPLE_USERS = [
    {
        "email": "eco_explorer@example.com",
        "username": "ecoexplorer",
        "password": "password123",
        "preferences": {
            "interests": ["nature", "history", "culture"],
            "pace": "slow",
            "sustainability_priority": 9,
            "budget_min": 2000,
            "budget_max": 5000
        }
    },
    {
        "email": "adventure_seeker@example.com",
        "username": "advseeker",
        "password": "password123",
        "preferences": {
            "interests": ["adventure", "nightlife", "food"],
            "pace": "fast",
            "sustainability_priority": 4,
            "budget_min": 1500,
            "budget_max": 3000
        }
    }
]

SAMPLE_ITINERARY_REQUESTS = [
    {
        "destination_id": 3,  # Kyoto
        "duration_days": 5,
        "interests": ["history", "nature", "culture"],
        "avoid_crowds": True,
        "carbon_optimized": True
    }
]

# Expected API responses for testing
EXPECTED_ITINERARY_RESPONSE = {
    "id": 1,
    "title": "5-Day Adventure",
    "total_carbon_estimate": 2.45,  # kg CO2
    "sustainability_score": 87.5,  # 0-100
    "budget_estimate": 1250,  # USD
    "activities": [
        {
            "poi_id": 1,
            "day_number": 1,
            "scheduled_time": "09:00-11:00",
            "carbon_cost": 0.12
        }
    ]
}

EXPECTED_HEATMAP = {
    "destination_id": 1,
    "hourly_visitors": [45, 67, 89, 234, 456, 567],  # 24 hours
    "total_visitors": 2847,
    "current_occupancy_percent": 62.4,
    "crowding_level": "medium"
}
