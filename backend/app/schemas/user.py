from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserOnboard(BaseModel):
    interests: List[str]  # e.g., ["history", "nature", "food"]
    pace: str = "moderate"  # slow, moderate, fast
    budget_min: Optional[float] = None
    budget_max: Optional[float] = None
    sustainability_priority: int = 5  # 1-10
    accessibility_needs: Optional[str] = None


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    interests: List[str]
    sustainability_priority: int
    total_carbon_offset: float

    class Config:
        from_attributes = True


class UserDetail(UserResponse):
    pace: str
    budget_min: Optional[float]
    budget_max: Optional[float]
    total_trips: int


class UserPreferenceSchema(BaseModel):
    interests: List[str]
    pace: str
    sustainability_priority: int
    budget_min: Optional[float]
    budget_max: Optional[float]
