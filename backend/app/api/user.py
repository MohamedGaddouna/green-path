from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models import User
from app.schemas import UserCreate, UserOnboard, UserResponse, UserDetail
from app.services import UserService

router = APIRouter(prefix="/api/v1/user", tags=["users"])


@router.post("/register", response_model=UserResponse)
def register(user_create: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    existing_user = UserService.get_user_by_email(user_create.email, db)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    user = UserService.create_user(
        email=user_create.email,
        username=user_create.username,
        password=user_create.password,
        full_name=user_create.full_name,
        db=db
    )
    return user


@router.post("/onboard/{user_id}", response_model=UserDetail)
def onboard_user(
    user_id: int,
    preferences: UserOnboard,
    db: Session = Depends(get_db)
):
    """Onboard user with preferences."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    updated_user = UserService.update_user_preferences(
        user_id=user_id,
        interests=preferences.interests,
        pace=preferences.pace,
        sustainability_priority=preferences.sustainability_priority,
        budget_min=preferences.budget_min,
        budget_max=preferences.budget_max,
        db=db
    )
    return updated_user


@router.get("/{user_id}", response_model=UserDetail)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user details."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user
