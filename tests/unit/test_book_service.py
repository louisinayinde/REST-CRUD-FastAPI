"""Unit tests for book service."""

import pytest
from sqlmodel import Session

from app.services.book_service import BookService
from app.schemas.book import BookCreate, BookUpdate
from app.core.exceptions import NotFoundError, ConflictError


class TestBookService:
    """Test cases for BookService."""
    
    def test_create_book_success(self, session: Session):
        """Test successful book creation."""
        service = BookService(session)
        book_data = BookCreate(
            title="New Book",
            author="New Author",
            isbn="1234567890",
            publication_year=2023,
            genre="Fiction",
            pages=250,
            language="en",
            description="A new book"
        )
        
        book = await service.create_book(book_data)
        
        assert book.title == "New Book"
        assert book.author == "New Author"
        assert book.isbn == "1234567890"
        assert book.publication_year == 2023
        assert book.genre == "Fiction"
        assert book.pages == 250
        assert book.language == "en"
        assert book.description == "A new book"
        assert book.id is not None
    
    def test_create_book_duplicate_isbn(self, session: Session, sample_book):
        """Test book creation with duplicate ISBN."""
        service = BookService(session)
        book_data = BookCreate(
            title="Different Book",
            author="Different Author",
            isbn="1234567890",  # Same as sample_book
            publication_year=2024
        )
        
        with pytest.raises(ConflictError) as exc_info:
            await service.create_book(book_data)
        
        assert "ISBN '1234567890' already exists" in str(exc_info.value)
    
    def test_get_book_success(self, session: Session, sample_book):
        """Test successful book retrieval."""
        service = BookService(session)
        
        book = await service.get_book(sample_book.id)
        
        assert book.id == sample_book.id
        assert book.title == sample_book.title
        assert book.author == sample_book.author
    
    def test_get_book_not_found(self, session: Session):
        """Test book retrieval with non-existent ID."""
        service = BookService(session)
        
        with pytest.raises(NotFoundError) as exc_info:
            await service.get_book(999)
        
        assert "Book with identifier '999' not found" in str(exc_info.value)
    
    def test_get_book_by_isbn(self, session: Session, sample_book):
        """Test book retrieval by ISBN."""
        service = BookService(session)
        
        book = await service.get_book_by_isbn("1234567890")
        
        assert book is not None
        assert book.isbn == "1234567890"
        assert book.id == sample_book.id
    
    def test_get_book_by_isbn_not_found(self, session: Session):
        """Test book retrieval by non-existent ISBN."""
        service = BookService(session)
        
        book = await service.get_book_by_isbn("9999999999")
        
        assert book is None
    
    def test_get_books_with_filters(self, session: Session):
        """Test book listing with filters."""
        service = BookService(session)
        
        # Create books with different authors and genres
        books_data = [
            BookCreate(title="Book 1", author="Author A", genre="Fiction"),
            BookCreate(title="Book 2", author="Author A", genre="Non-Fiction"),
            BookCreate(title="Book 3", author="Author B", genre="Fiction"),
        ]
        
        for book_data in books_data:
            await service.create_book(book_data)
        
        # Filter by author
        books_by_author = await service.get_books(author="Author A")
        assert len(books_by_author) == 2
        
        # Filter by genre
        books_by_genre = await service.get_books(genre="Fiction")
        assert len(books_by_genre) == 2
        
        # Search
        books_search = await service.get_books(search="Book 1")
        assert len(books_search) == 1
        assert books_search[0].title == "Book 1"
    
    def test_update_book_success(self, session: Session, sample_book):
        """Test successful book update."""
        service = BookService(session)
        update_data = BookUpdate(
            title="Updated Title",
            pages=300
        )
        
        updated_book = await service.update_book(sample_book.id, update_data)
        
        assert updated_book.title == "Updated Title"
        assert updated_book.pages == 300
        assert updated_book.author == sample_book.author  # Unchanged
    
    def test_update_book_not_found(self, session: Session):
        """Test book update with non-existent ID."""
        service = BookService(session)
        update_data = BookUpdate(title="Updated Title")
        
        with pytest.raises(NotFoundError):
            await service.update_book(999, update_data)
    
    def test_delete_book_success(self, session: Session, sample_book):
        """Test successful book deletion."""
        service = BookService(session)
        
        result = await service.delete_book(sample_book.id)
        
        assert result is True
        
        # Verify book is deleted
        with pytest.raises(NotFoundError):
            await service.get_book(sample_book.id)
    
    def test_delete_book_not_found(self, session: Session):
        """Test book deletion with non-existent ID."""
        service = BookService(session)
        
        with pytest.raises(NotFoundError):
            await service.delete_book(999)

