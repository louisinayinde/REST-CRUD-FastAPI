"""Book service for business logic."""

from typing import List, Optional
from sqlmodel import Session, select

from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate
from app.core.exceptions import NotFoundError, ConflictError
from app.core.logging import get_logger

logger = get_logger(__name__)


class BookService:
    """Service for book operations."""
    
    def __init__(self, session: Session):
        self.session = session
    
    async def create_book(self, book_data: BookCreate) -> Book:
        """Create a new book."""
        logger.info("Creating new book", title=book_data.title, author=book_data.author)
        
        # Check if ISBN already exists (if provided)
        if book_data.isbn:
            existing_book = await self.get_book_by_isbn(book_data.isbn)
            if existing_book:
                raise ConflictError("Book", f"ISBN '{book_data.isbn}' already exists")
        
        # Create book
        book = Book(**book_data.model_dump())
        self.session.add(book)
        self.session.commit()
        self.session.refresh(book)
        
        logger.info("Book created successfully", book_id=book.id, title=book.title)
        return book
    
    async def get_book(self, book_id: int) -> Book:
        """Get book by ID."""
        book = self.session.get(Book, book_id)
        if not book:
            raise NotFoundError("Book", book_id)
        return book
    
    async def get_book_by_isbn(self, isbn: str) -> Optional[Book]:
        """Get book by ISBN."""
        statement = select(Book).where(Book.isbn == isbn)
        return self.session.exec(statement).first()
    
    async def get_books(
        self,
        skip: int = 0,
        limit: int = 100,
        author: Optional[str] = None,
        genre: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Book]:
        """Get list of books with pagination and filtering."""
        statement = select(Book)
        
        if author:
            statement = statement.where(Book.author.ilike(f"%{author}%"))
        
        if genre:
            statement = statement.where(Book.genre.ilike(f"%{genre}%"))
        
        if search:
            statement = statement.where(
                (Book.title.ilike(f"%{search}%")) |
                (Book.author.ilike(f"%{search}%")) |
                (Book.description.ilike(f"%{search}%"))
            )
        
        statement = statement.offset(skip).limit(limit)
        return list(self.session.exec(statement))
    
    async def update_book(self, book_id: int, book_data: BookUpdate) -> Book:
        """Update book."""
        book = await self.get_book(book_id)
        
        # Check for ISBN conflicts if ISBN is being updated
        if book_data.isbn and book_data.isbn != book.isbn:
            existing_book = await self.get_book_by_isbn(book_data.isbn)
            if existing_book:
                raise ConflictError("Book", f"ISBN '{book_data.isbn}' already exists")
        
        # Update fields
        update_data = book_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(book, field, value)
        
        self.session.add(book)
        self.session.commit()
        self.session.refresh(book)
        
        logger.info("Book updated successfully", book_id=book.id, title=book.title)
        return book
    
    async def delete_book(self, book_id: int) -> bool:
        """Delete book."""
        book = await self.get_book(book_id)
        self.session.delete(book)
        self.session.commit()
        
        logger.info("Book deleted successfully", book_id=book_id, title=book.title)
        return True
    
    async def count_books(
        self,
        author: Optional[str] = None,
        genre: Optional[str] = None,
        search: Optional[str] = None
    ) -> int:
        """Count total books."""
        statement = select(Book)
        
        if author:
            statement = statement.where(Book.author.ilike(f"%{author}%"))
        
        if genre:
            statement = statement.where(Book.genre.ilike(f"%{genre}%"))
        
        if search:
            statement = statement.where(
                (Book.title.ilike(f"%{search}%")) |
                (Book.author.ilike(f"%{search}%")) |
                (Book.description.ilike(f"%{search}%"))
            )
        
        return len(list(self.session.exec(statement)))

