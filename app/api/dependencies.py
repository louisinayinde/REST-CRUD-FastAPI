"""API dependencies."""

from typing import Generator
from fastapi import Depends
from sqlmodel import Session

from app.db.session import get_session
from app.services.user_service import UserService
from app.services.book_service import BookService


def get_user_service(session: Session = Depends(get_session)) -> UserService:
    """Get user service instance."""
    return UserService(session)


def get_book_service(session: Session = Depends(get_session)) -> BookService:
    """Get book service instance."""
    return BookService(session)

