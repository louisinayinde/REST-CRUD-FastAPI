"""Test configuration and fixtures."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, create_engine, SQLModel
from sqlmodel.pool import StaticPool

from app.main import app
from app.db.session import get_session
from app.models.user import User
from app.models.book import Book


@pytest.fixture(name="session")
def session_fixture():
    """Create a test database session."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    """Create a test client with database session."""
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


@pytest.fixture(name="sample_user")
def sample_user_fixture(session: Session):
    """Create a sample user for testing."""
    user = User(
        username="testuser",
        email="test@example.com",
        full_name="Test User",
        age=25,
        is_active=True
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@pytest.fixture(name="sample_book")
def sample_book_fixture(session: Session):
    """Create a sample book for testing."""
    book = Book(
        title="Test Book",
        author="Test Author",
        isbn="1234567890",
        publication_year=2023,
        genre="Fiction",
        pages=200,
        language="en",
        description="A test book"
    )
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

