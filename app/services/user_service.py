"""User service for business logic."""

from typing import List, Optional
from sqlmodel import Session, select

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.exceptions import NotFoundError, ConflictError
from app.core.logging import get_logger

logger = get_logger(__name__)


class UserService:
    """Service for user operations."""
    
    def __init__(self, session: Session):
        self.session = session
    
    async def create_user(self, user_data: UserCreate) -> User:
        """Create a new user."""
        logger.info("Creating new user", username=user_data.username)
        
        # Check if username already exists
        existing_user = await self.get_user_by_username(user_data.username)
        if existing_user:
            raise ConflictError("User", f"username '{user_data.username}' already exists")
        
        # Check if email already exists
        existing_email = await self.get_user_by_email(user_data.email)
        if existing_email:
            raise ConflictError("User", f"email '{user_data.email}' already exists")
        
        # Create user
        user = User(**user_data.model_dump())
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        
        logger.info("User created successfully", user_id=user.id, username=user.username)
        return user
    
    async def get_user(self, user_id: int) -> User:
        """Get user by ID."""
        user = self.session.get(User, user_id)
        if not user:
            raise NotFoundError("User", user_id)
        return user
    
    async def get_user_by_username(self, username: str) -> Optional[User]:
        """Get user by username."""
        statement = select(User).where(User.username == username)
        return self.session.exec(statement).first()
    
    async def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        statement = select(User).where(User.email == email)
        return self.session.exec(statement).first()
    
    async def get_users(
        self, 
        skip: int = 0, 
        limit: int = 100,
        is_active: Optional[bool] = None
    ) -> List[User]:
        """Get list of users with pagination and filtering."""
        statement = select(User)
        
        if is_active is not None:
            statement = statement.where(User.is_active == is_active)
        
        statement = statement.offset(skip).limit(limit)
        return list(self.session.exec(statement))
    
    async def update_user(self, user_id: int, user_data: UserUpdate) -> User:
        """Update user."""
        user = await self.get_user(user_id)
        
        # Check for username conflicts if username is being updated
        if user_data.username and user_data.username != user.username:
            existing_user = await self.get_user_by_username(user_data.username)
            if existing_user:
                raise ConflictError("User", f"username '{user_data.username}' already exists")
        
        # Check for email conflicts if email is being updated
        if user_data.email and user_data.email != user.email:
            existing_email = await self.get_user_by_email(user_data.email)
            if existing_email:
                raise ConflictError("User", f"email '{user_data.email}' already exists")
        
        # Update fields
        update_data = user_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        
        logger.info("User updated successfully", user_id=user.id, username=user.username)
        return user
    
    async def delete_user(self, user_id: int) -> bool:
        """Delete user."""
        user = await self.get_user(user_id)
        self.session.delete(user)
        self.session.commit()
        
        logger.info("User deleted successfully", user_id=user_id, username=user.username)
        return True
    
    async def count_users(self, is_active: Optional[bool] = None) -> int:
        """Count total users."""
        statement = select(User)
        if is_active is not None:
            statement = statement.where(User.is_active == is_active)
        
        return len(list(self.session.exec(statement)))

