"""Database session management."""

from sqlmodel import Session, create_engine

from app.core.config import settings

# Create database engine
engine = create_engine(
    settings.database_url,
    echo=settings.database_echo,
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}
)


def get_session() -> Session:
    """Get database session."""
    with Session(engine) as session:
        yield session

