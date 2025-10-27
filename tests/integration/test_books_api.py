"""Integration tests for books API."""

import pytest
from fastapi.testclient import TestClient


class TestBooksAPI:
    """Test cases for books API endpoints."""
    
    def test_create_book_success(self, client: TestClient):
        """Test successful book creation via API."""
        book_data = {
            "title": "API Book",
            "author": "API Author",
            "isbn": "9876543210",
            "publication_year": 2023,
            "genre": "Fiction",
            "pages": 300,
            "language": "en",
            "description": "A book created via API"
        }
        
        response = client.post("/api/v1/books/", json=book_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "API Book"
        assert data["author"] == "API Author"
        assert data["isbn"] == "9876543210"
        assert data["publication_year"] == 2023
        assert data["genre"] == "Fiction"
        assert data["pages"] == 300
        assert data["language"] == "en"
        assert data["description"] == "A book created via API"
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_book_validation_error(self, client: TestClient):
        """Test book creation with validation errors."""
        book_data = {
            "title": "",  # Empty title
            "author": "",  # Empty author
            "publication_year": 999,  # Invalid year
            "pages": -1,  # Invalid pages
            "age": -1  # Invalid field
        }
        
        response = client.post("/api/v1/books/", json=book_data)
        
        assert response.status_code == 422
    
    def test_create_book_duplicate_isbn(self, client: TestClient, sample_book):
        """Test book creation with duplicate ISBN."""
        book_data = {
            "title": "Different Book",
            "author": "Different Author",
            "isbn": "1234567890",  # Same as sample_book
            "publication_year": 2024
        }
        
        response = client.post("/api/v1/books/", json=book_data)
        
        assert response.status_code == 409
        assert "ISBN '1234567890' already exists" in response.json()["error"]
    
    def test_get_books_list(self, client: TestClient, sample_book):
        """Test getting books list."""
        response = client.get("/api/v1/books/")
        
        assert response.status_code == 200
        data = response.json()
        assert "books" in data
        assert "total" in data
        assert "page" in data
        assert "size" in data
        assert len(data["books"]) >= 1
        assert data["total"] >= 1
    
    def test_get_books_with_pagination(self, client: TestClient):
        """Test books list with pagination."""
        response = client.get("/api/v1/books/?page=1&size=5")
        
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1
        assert data["size"] == 5
        assert len(data["books"]) <= 5
    
    def test_get_books_with_filters(self, client: TestClient, sample_book):
        """Test books list with filters."""
        # Filter by author
        response = client.get("/api/v1/books/?author=Test Author")
        assert response.status_code == 200
        data = response.json()
        for book in data["books"]:
            assert "Test Author" in book["author"]
        
        # Filter by genre
        response = client.get("/api/v1/books/?genre=Fiction")
        assert response.status_code == 200
        data = response.json()
        for book in data["books"]:
            assert "Fiction" in book["genre"]
        
        # Search
        response = client.get("/api/v1/books/?search=Test")
        assert response.status_code == 200
        data = response.json()
        # At least one book should match the search
    
    def test_get_book_by_id(self, client: TestClient, sample_book):
        """Test getting book by ID."""
        response = client.get(f"/api/v1/books/{sample_book.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == sample_book.id
        assert data["title"] == sample_book.title
        assert data["author"] == sample_book.author
    
    def test_get_book_not_found(self, client: TestClient):
        """Test getting non-existent book."""
        response = client.get("/api/v1/books/999")
        
        assert response.status_code == 404
        assert "Book with identifier '999' not found" in response.json()["error"]
    
    def test_update_book_success(self, client: TestClient, sample_book):
        """Test successful book update."""
        update_data = {
            "title": "Updated Title",
            "pages": 250
        }
        
        response = client.put(f"/api/v1/books/{sample_book.id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["pages"] == 250
        assert data["author"] == sample_book.author  # Unchanged
    
    def test_update_book_not_found(self, client: TestClient):
        """Test updating non-existent book."""
        update_data = {"title": "Updated Title"}
        
        response = client.put("/api/v1/books/999", json=update_data)
        
        assert response.status_code == 404
        assert "Book with identifier '999' not found" in response.json()["error"]
    
    def test_delete_book_success(self, client: TestClient, sample_book):
        """Test successful book deletion."""
        response = client.delete(f"/api/v1/books/{sample_book.id}")
        
        assert response.status_code == 204
        
        # Verify book is deleted
        get_response = client.get(f"/api/v1/books/{sample_book.id}")
        assert get_response.status_code == 404
    
    def test_delete_book_not_found(self, client: TestClient):
        """Test deleting non-existent book."""
        response = client.delete("/api/v1/books/999")
        
        assert response.status_code == 404
        assert "Book with identifier '999' not found" in response.json()["error"]

