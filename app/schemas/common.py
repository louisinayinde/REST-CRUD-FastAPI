"""Common Pydantic schemas."""

from typing import Optional
from pydantic import BaseModel, Field


class PaginationParams(BaseModel):
    """Pagination parameters."""
    
    page: int = Field(
        default=1,
        ge=1,
        description="Page number (1-based)"
    )
    size: int = Field(
        default=10,
        ge=1,
        le=100,
        description="Number of items per page"
    )


class SearchParams(BaseModel):
    """Search parameters."""
    
    query: Optional[str] = Field(
        default=None,
        max_length=255,
        description="Search query"
    )


class ErrorResponse(BaseModel):
    """Error response schema."""
    
    error: str = Field(description="Error message")
    details: Optional[dict] = Field(default=None, description="Error details")
    code: Optional[str] = Field(default=None, description="Error code")


class MessageResponse(BaseModel):
    """Message response schema."""
    
    message: str = Field(description="Response message")


class HealthResponse(BaseModel):
    """Health check response schema."""
    
    status: str = Field(description="Service status")
    version: str = Field(description="Application version")
    timestamp: str = Field(description="Current timestamp")

