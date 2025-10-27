"""Book Pydantic schemas."""

from typing import Optional
from pydantic import BaseModel

from app.models.book import BookBase


class BookCreate(BookBase):
    """Schema for creating a book."""
    pass


class BookUpdate(BaseModel):
    """Schema for updating a book."""
    
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None
    publication_year: Optional[int] = None
    genre: Optional[str] = None
    pages: Optional[int] = None
    language: Optional[str] = None
    description: Optional[str] = None


class BookResponse(BookBase):
    """Schema for book response."""
    
    id: int
    created_at: str
    updated_at: str
    
    class Config:
        from_attributes = True


class BookListResponse(BaseModel):
    """Schema for book list response."""
    
    books: list[BookResponse]
    total: int
    page: int
    size: int

