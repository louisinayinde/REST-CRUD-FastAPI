"""Book API endpoints."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query

from app.services.book_service import BookService
from app.schemas.book import BookCreate, BookUpdate, BookResponse, BookListResponse
from app.schemas.common import PaginationParams
from app.core.exceptions import NotFoundError, ConflictError, ValidationError
from app.api.dependencies import get_book_service

router = APIRouter()


@router.post("/", response_model=BookResponse, status_code=201)
async def create_book(
    book_data: BookCreate,
    book_service: BookService = Depends(get_book_service)
):
    """Create a new book."""
    try:
        book = await book_service.create_book(book_data)
        return BookResponse.model_validate(book)
    except ConflictError as e:
        raise HTTPException(status_code=409, detail=e.message)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.message)


@router.get("/", response_model=BookListResponse)
async def get_books(
    pagination: PaginationParams = Depends(),
    author: Optional[str] = Query(None, description="Filter by author"),
    genre: Optional[str] = Query(None, description="Filter by genre"),
    search: Optional[str] = Query(None, description="Search in title, author, or description"),
    book_service: BookService = Depends(get_book_service)
):
    """Get list of books with pagination and filtering."""
    skip = (pagination.page - 1) * pagination.size
    limit = pagination.size
    
    books = await book_service.get_books(
        skip=skip,
        limit=limit,
        author=author,
        genre=genre,
        search=search
    )
    total = await book_service.count_books(
        author=author,
        genre=genre,
        search=search
    )
    
    return BookListResponse(
        books=[BookResponse.model_validate(book) for book in books],
        total=total,
        page=pagination.page,
        size=pagination.size
    )


@router.get("/{book_id}", response_model=BookResponse)
async def get_book(
    book_id: int,
    book_service: BookService = Depends(get_book_service)
):
    """Get book by ID."""
    try:
        book = await book_service.get_book(book_id)
        return BookResponse.model_validate(book)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.put("/{book_id}", response_model=BookResponse)
async def update_book(
    book_id: int,
    book_data: BookUpdate,
    book_service: BookService = Depends(get_book_service)
):
    """Update book."""
    try:
        book = await book_service.update_book(book_id, book_data)
        return BookResponse.model_validate(book)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=e.message)
    except ConflictError as e:
        raise HTTPException(status_code=409, detail=e.message)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.message)


@router.delete("/{book_id}", status_code=204)
async def delete_book(
    book_id: int,
    book_service: BookService = Depends(get_book_service)
):
    """Delete book."""
    try:
        await book_service.delete_book(book_id)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=e.message)

