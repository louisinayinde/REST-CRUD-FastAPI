"""User Pydantic schemas."""

from typing import Optional
from pydantic import BaseModel, EmailStr

from app.models.user import UserBase


class UserCreate(UserBase):
    """Schema for creating a user."""
    pass


class UserUpdate(BaseModel):
    """Schema for updating a user."""
    
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    age: Optional[int] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    """Schema for user response."""
    
    id: int
    created_at: str
    updated_at: str
    
    class Config:
        from_attributes = True


class UserListResponse(BaseModel):
    """Schema for user list response."""
    
    users: list[UserResponse]
    total: int
    page: int
    size: int

