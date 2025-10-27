"""Base model classes."""

from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class TimestampMixin(SQLModel):
    """Mixin for timestamp fields."""
    
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp"
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp"
    )


class BaseModel(SQLModel):
    """Base model with common fields."""
    
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Unique identifier"
    )

