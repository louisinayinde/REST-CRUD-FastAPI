"""Integration tests for users API."""

import pytest
from fastapi.testclient import TestClient


class TestUsersAPI:
    """Test cases for users API endpoints."""
    
    def test_create_user_success(self, client: TestClient):
        """Test successful user creation via API."""
        user_data = {
            "username": "apiuser",
            "email": "apiuser@example.com",
            "full_name": "API User",
            "age": 28
        }
        
        response = client.post("/api/v1/users/", json=user_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == "apiuser"
        assert data["email"] == "apiuser@example.com"
        assert data["full_name"] == "API User"
        assert data["age"] == 28
        assert data["is_active"] is True
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_user_validation_error(self, client: TestClient):
        """Test user creation with validation errors."""
        user_data = {
            "username": "ab",  # Too short
            "email": "invalid-email",  # Invalid email
            "full_name": "",  # Empty name
            "age": -1  # Invalid age
        }
        
        response = client.post("/api/v1/users/", json=user_data)
        
        assert response.status_code == 422
    
    def test_create_user_duplicate_username(self, client: TestClient, sample_user):
        """Test user creation with duplicate username."""
        user_data = {
            "username": "testuser",  # Same as sample_user
            "email": "different@example.com",
            "full_name": "Different User"
        }
        
        response = client.post("/api/v1/users/", json=user_data)
        
        assert response.status_code == 409
        assert "username 'testuser' already exists" in response.json()["error"]
    
    def test_get_users_list(self, client: TestClient, sample_user):
        """Test getting users list."""
        response = client.get("/api/v1/users/")
        
        assert response.status_code == 200
        data = response.json()
        assert "users" in data
        assert "total" in data
        assert "page" in data
        assert "size" in data
        assert len(data["users"]) >= 1
        assert data["total"] >= 1
    
    def test_get_users_with_pagination(self, client: TestClient):
        """Test users list with pagination."""
        response = client.get("/api/v1/users/?page=1&size=5")
        
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1
        assert data["size"] == 5
        assert len(data["users"]) <= 5
    
    def test_get_users_with_filter(self, client: TestClient, sample_user):
        """Test users list with active filter."""
        response = client.get("/api/v1/users/?is_active=true")
        
        assert response.status_code == 200
        data = response.json()
        for user in data["users"]:
            assert user["is_active"] is True
    
    def test_get_user_by_id(self, client: TestClient, sample_user):
        """Test getting user by ID."""
        response = client.get(f"/api/v1/users/{sample_user.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == sample_user.id
        assert data["username"] == sample_user.username
        assert data["email"] == sample_user.email
    
    def test_get_user_not_found(self, client: TestClient):
        """Test getting non-existent user."""
        response = client.get("/api/v1/users/999")
        
        assert response.status_code == 404
        assert "User with identifier '999' not found" in response.json()["error"]
    
    def test_update_user_success(self, client: TestClient, sample_user):
        """Test successful user update."""
        update_data = {
            "full_name": "Updated Name",
            "age": 26
        }
        
        response = client.put(f"/api/v1/users/{sample_user.id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["full_name"] == "Updated Name"
        assert data["age"] == 26
        assert data["username"] == sample_user.username  # Unchanged
    
    def test_update_user_not_found(self, client: TestClient):
        """Test updating non-existent user."""
        update_data = {"full_name": "Updated Name"}
        
        response = client.put("/api/v1/users/999", json=update_data)
        
        assert response.status_code == 404
        assert "User with identifier '999' not found" in response.json()["error"]
    
    def test_delete_user_success(self, client: TestClient, sample_user):
        """Test successful user deletion."""
        response = client.delete(f"/api/v1/users/{sample_user.id}")
        
        assert response.status_code == 204
        
        # Verify user is deleted
        get_response = client.get(f"/api/v1/users/{sample_user.id}")
        assert get_response.status_code == 404
    
    def test_delete_user_not_found(self, client: TestClient):
        """Test deleting non-existent user."""
        response = client.delete("/api/v1/users/999")
        
        assert response.status_code == 404
        assert "User with identifier '999' not found" in response.json()["error"]

