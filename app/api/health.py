"""Health check endpoints."""

from datetime import datetime
from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.schemas.common import HealthResponse
from app.core.config import settings
from app.db.session import get_session

router = APIRouter()


@router.get("/", response_model=HealthResponse)
async def health_check():
    """Basic health check."""
    return HealthResponse(
        status="healthy",
        version=settings.app_version,
        timestamp=datetime.utcnow().isoformat()
    )


@router.get("/ready", response_model=HealthResponse)
async def readiness_check(session: Session = Depends(get_session)):
    """Readiness check with database connectivity."""
    try:
        # Test database connection
        session.exec("SELECT 1")
        return HealthResponse(
            status="ready",
            version=settings.app_version,
            timestamp=datetime.utcnow().isoformat()
        )
    except Exception as e:
        return HealthResponse(
            status="not_ready",
            version=settings.app_version,
            timestamp=datetime.utcnow().isoformat()
        )

