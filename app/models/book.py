"""Book model."""

from typing import Optional
from sqlmodel import Field, SQLModel

from app.models.base import BaseModel, TimestampMixin


class BookBase(SQLModel):
    """Base book model with common fields."""
    
    title: str = Field(
        min_length=1,
        max_length=255,
        description="Title of the book"
    )
    author: str = Field(
        min_length=1,
        max_length=255,
        description="Author of the book"
    )
    isbn: Optional[str] = Field(
        default=None,
        max_length=20,
        description="International Standard Book Number"
    )
    publication_year: Optional[int] = Field(
        default=None,
        ge=1000,
        le=2025,
        description="Year of publication"
    )
    genre: Optional[str] = Field(
        default=None,
        max_length=100,
        description="Genre of the book"
    )
    pages: Optional[int] = Field(
        default=None,
        ge=1,
        le=10000,
        description="Number of pages"
    )
    language: str = Field(
        default="en",
        max_length=10,
        description="Language of the book (ISO code)"
    )
    description: Optional[str] = Field(
        default=None,
        description="Description of the book"
    )


class Book(BookBase, BaseModel, TimestampMixin, table=True):
    """Book database model."""
    
    __tablename__ = "books"
    
    # Override to ensure proper indexing
    isbn: Optional[str] = Field(
        default=None,
        max_length=20,
        unique=True,
        index=True,
        description="International Standard Book Number"
    )
    author: str = Field(
        min_length=1,
        max_length=255,
        index=True,
        description="Author of the book"
    )
    genre: Optional[str] = Field(
        default=None,
        max_length=100,
        index=True,
        description="Genre of the book"
    )

