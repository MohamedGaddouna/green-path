from sqlalchemy.orm import Session
from app.models import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService:
    """Service for user management."""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password."""
        return pwd_context.hash(password)
    
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """Verify password."""
        return pwd_context.verify(plain_password, hashed_password)
    
    @staticmethod
    def create_user(
        email: str,
        username: str,
        password: str,
        full_name: str = None,
        db: Session = None
    ) -> User:
        """Create new user."""
        hashed_password = UserService.hash_password(password)
        user = User(
            email=email,
            username=username,
            hashed_password=hashed_password,
            full_name=full_name
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def get_user_by_email(email: str, db: Session) -> User:
        """Get user by email."""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_user_by_username(username: str, db: Session) -> User:
        """Get user by username."""
        return db.query(User).filter(User.username == username).first()
    
    @staticmethod
    def update_user_preferences(
        user_id: int,
        interests: list,
        pace: str,
        sustainability_priority: int,
        budget_min: float = None,
        budget_max: float = None,
        db: Session = None
    ) -> User:
        """Update user preferences."""
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            user.interests = interests
            user.pace = pace
            user.sustainability_priority = sustainability_priority
            user.budget_min = budget_min
            user.budget_max = budget_max
            db.commit()
            db.refresh(user)
        return user
