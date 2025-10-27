"""Unit tests for user service."""

import pytest
from sqlmodel import Session

from app.services.user_service import UserService
from app.schemas.user import UserCreate, UserUpdate
from app.core.exceptions import NotFoundError, ConflictError


class TestUserService:
    """Test cases for UserService."""
    
    def test_create_user_success(self, session: Session):
        """Test successful user creation."""
        service = UserService(session)
        user_data = UserCreate(
            username="newuser",
            email="newuser@example.com",
            full_name="New User",
            age=30
        )
        
        user = await service.create_user(user_data)
        
        assert user.username == "newuser"
        assert user.email == "newuser@example.com"
        assert user.full_name == "New User"
        assert user.age == 30
        assert user.is_active is True
        assert user.id is not None
    
    def test_create_user_duplicate_username(self, session: Session, sample_user):
        """Test user creation with duplicate username."""
        service = UserService(session)
        user_data = UserCreate(
            username="testuser",  # Same as sample_user
            email="different@example.com",
            full_name="Different User"
        )
        
        with pytest.raises(ConflictError) as exc_info:
            await service.create_user(user_data)
        
        assert "username 'testuser' already exists" in str(exc_info.value)
    
    def test_create_user_duplicate_email(self, session: Session, sample_user):
        """Test user creation with duplicate email."""
        service = UserService(session)
        user_data = UserCreate(
            username="differentuser",
            email="test@example.com",  # Same as sample_user
            full_name="Different User"
        )
        
        with pytest.raises(ConflictError) as exc_info:
            await service.create_user(user_data)
        
        assert "email 'test@example.com' already exists" in str(exc_info.value)
    
    def test_get_user_success(self, session: Session, sample_user):
        """Test successful user retrieval."""
        service = UserService(session)
        
        user = await service.get_user(sample_user.id)
        
        assert user.id == sample_user.id
        assert user.username == sample_user.username
        assert user.email == sample_user.email
    
    def test_get_user_not_found(self, session: Session):
        """Test user retrieval with non-existent ID."""
        service = UserService(session)
        
        with pytest.raises(NotFoundError) as exc_info:
            await service.get_user(999)
        
        assert "User with identifier '999' not found" in str(exc_info.value)
    
    def test_get_user_by_username(self, session: Session, sample_user):
        """Test user retrieval by username."""
        service = UserService(session)
        
        user = await service.get_user_by_username("testuser")
        
        assert user is not None
        assert user.username == "testuser"
        assert user.id == sample_user.id
    
    def test_get_user_by_username_not_found(self, session: Session):
        """Test user retrieval by non-existent username."""
        service = UserService(session)
        
        user = await service.get_user_by_username("nonexistent")
        
        assert user is None
    
    def test_get_users_with_pagination(self, session: Session):
        """Test user listing with pagination."""
        service = UserService(session)
        
        # Create multiple users
        for i in range(5):
            user_data = UserCreate(
                username=f"user{i}",
                email=f"user{i}@example.com",
                full_name=f"User {i}"
            )
            await service.create_user(user_data)
        
        users = await service.get_users(skip=0, limit=3)
        
        assert len(users) == 3
    
    def test_update_user_success(self, session: Session, sample_user):
        """Test successful user update."""
        service = UserService(session)
        update_data = UserUpdate(
            full_name="Updated Name",
            age=26
        )
        
        updated_user = await service.update_user(sample_user.id, update_data)
        
        assert updated_user.full_name == "Updated Name"
        assert updated_user.age == 26
        assert updated_user.username == sample_user.username  # Unchanged
    
    def test_update_user_not_found(self, session: Session):
        """Test user update with non-existent ID."""
        service = UserService(session)
        update_data = UserUpdate(full_name="Updated Name")
        
        with pytest.raises(NotFoundError):
            await service.update_user(999, update_data)
    
    def test_delete_user_success(self, session: Session, sample_user):
        """Test successful user deletion."""
        service = UserService(session)
        
        result = await service.delete_user(sample_user.id)
        
        assert result is True
        
        # Verify user is deleted
        with pytest.raises(NotFoundError):
            await service.get_user(sample_user.id)
    
    def test_delete_user_not_found(self, session: Session):
        """Test user deletion with non-existent ID."""
        service = UserService(session)
        
        with pytest.raises(NotFoundError):
            await service.delete_user(999)

