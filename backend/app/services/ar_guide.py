"""
AR Guide System Module

Provides AR-enhanced interpretive guides for heritage sites and cultural locations.
Integrates location-based AR content delivery.
"""

import json
from typing import Optional, Dict, List
from dataclasses import dataclass


@dataclass
class ARGuideContent:
    """AR guide content for a POI."""
    poi_id: int
    poi_name: str
    description: str
    audio_url: Optional[str]
    ar_model_url: Optional[str]
    conservation_tips: List[str]
    language: str = "en"


class ARGuideService:
    """Service for AR guide generation and delivery."""
    
    def __init__(self):
        self.guides = {}
    
    @staticmethod
    def generate_ar_guide(poi_id: int, poi_name: str, description: str) -> ARGuideContent:
        """Generate AR guide content for a POI."""
        conservation_tips = [
            "Respect the preservation zone - stay on marked paths",
            "Do not touch delicate architectural elements",
            "Photography without flash to protect artworks",
            "Keep noise levels low in sacred spaces",
            "Learn about local conservation efforts"
        ]
        
        guide = ARGuideContent(
            poi_id=poi_id,
            poi_name=poi_name,
            description=description,
            audio_url=f"/audio/guides/{poi_id}.mp3",
            ar_model_url=f"/models/{poi_id}.glb",
            conservation_tips=conservation_tips
        )
        
        return guide
    
    @staticmethod
    def get_audio_guide(poi_id: int, language: str = "en") -> Dict:
        """Get audio guide for POI."""
        return {
            "poi_id": poi_id,
            "language": language,
            "audio_url": f"/audio/guides/{poi_id}_{language}.mp3",
            "duration_seconds": 180,
            "transcript_available": True
        }
    
    @staticmethod
    def get_ar_model(poi_id: int) -> Dict:
        """Get 3D AR model for POI."""
        return {
            "poi_id": poi_id,
            "model_url": f"/models/{poi_id}.glb",
            "model_format": "glTF 2.0",
            "scale": 1.0,
            "annotations": [
                {"position": [0, 1, 0], "text": "Key historical feature"},
                {"position": [1, 0, 0], "text": "Architectural detail"}
            ]
        }
    
    @staticmethod
    def create_visitor_flow_guide(poi_id: int, capacity: int) -> Dict:
        """Create adaptive visitor flow guidance."""
        return {
            "poi_id": poi_id,
            "recommended_entry_time": "09:00-11:00",
            "expected_duration_minutes": 45,
            "capacity": capacity,
            "current_occupancy_percent": 65,
            "suggested_path": [
                {"zone": "entrance", "time_minutes": 5},
                {"zone": "main_hall", "time_minutes": 20},
                {"zone": "exhibits", "time_minutes": 15},
                {"zone": "exit", "time_minutes": 5}
            ],
            "crowding_alert": "Medium crowding expected - consider visiting at 14:00 instead"
        }


# Example AR guide content
AR_GUIDE_TEMPLATES = {
    "sagrada_familia": {
        "description": "Gaudí's unfinished masterpiece blending Gothic and Catalan Modernism",
        "key_features": [
            "Nativity Facade - intricately carved scenes of Christ's birth",
            "Passion Facade - dramatic angular forms and controversial designs",
            "Glory Facade - currently under construction",
            "Interior Columns - nature-inspired tree-like structures"
        ],
        "conservation_message": "This site has taken 150+ years to construct. Your respectful visit helps preserve it for future generations."
    },
    "fushimi_inari": {
        "description": "Iconic Shinto shrine famous for thousands of vermillion torii gates",
        "key_features": [
            "Thousands of torii gates donated by devotees",
            "Mountain paths with shrine buildings at various levels",
            "Fox statues (kitsune) representing the shrine's messengers",
            "Lantern displays creating magical nighttime atmosphere"
        ],
        "conservation_message": "Help maintain these historic structures by respecting access restrictions and staying on designated paths."
    },
    "st_basilica_san_marco": {
        "description": "Byzantine basilica with golden mosaics in Venice's heart",
        "key_features": [
            "Intricate Byzantine mosaics covering walls and ceilings",
            "Bronze horses (replicas of original Venetian monuments)",
            "Treasury with sacred relics",
            "Crypt with 12th-century structures"
        ],
        "conservation_message": "Water damage is a constant threat. Tourism revenue helps fund critical preservation efforts."
    }
}
