"""User model."""

from typing import Optional
from sqlmodel import Field, SQLModel

from app.models.base import BaseModel, TimestampMixin


class UserBase(SQLModel):
    """Base user model with common fields."""
    
    username: str = Field(
        min_length=3,
        max_length=50,
        unique=True,
        description="Unique username"
    )
    email: str = Field(
        regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
        description="Valid email address"
    )
    full_name: str = Field(
        min_length=1,
        max_length=255,
        description="Full name of the user"
    )
    age: Optional[int] = Field(
        default=None,
        ge=0,
        le=150,
        description="Age of the user (0-150)"
    )
    is_active: bool = Field(
        default=True,
        description="Whether the user is active"
    )


class User(UserBase, BaseModel, TimestampMixin, table=True):
    """User database model."""
    
    __tablename__ = "users"
    
    # Override to ensure proper indexing
    username: str = Field(
        min_length=3,
        max_length=50,
        unique=True,
        index=True,
        description="Unique username"
    )
    email: str = Field(
        regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
        unique=True,
        index=True,
        description="Valid email address"
    )

