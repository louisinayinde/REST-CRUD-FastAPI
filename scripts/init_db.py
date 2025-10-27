"""Initialize database with tables and seed data."""

import asyncio
from sqlmodel import SQLModel, create_engine

from app.core.config import settings
from app.models.user import User
from app.models.book import UserBase, BookBase
from app.core.logging import get_logger

logger = get_logger(__name__)


def create_tables() -> None:
    """Create all database tables."""
    logger.info("Creating database tables...")
    
    engine = create_engine(
        settings.database_url,
        echo=settings.database_echo
    )
    
    SQLModel.metadata.create_all(engine)
    logger.info("Database tables created successfully")


def seed_data() -> None:
    """Seed database with initial data."""
    logger.info("Seeding database with initial data...")
    
    from sqlmodel import Session
    
    engine = create_engine(
        settings.database_url,
        echo=settings.database_echo
    )
    
    # Sample users
    sample_users = [
        UserBase(
            username="john_doe",
            email="john.doe@example.com",
            full_name="John Doe",
            age=30,
            is_active=True
        ),
        UserBase(
            username="jane_smith",
            email="jane.smith@example.com",
            full_name="Jane Smith",
            age=25,
            is_active=True
        ),
        UserBase(
            username="bob_wilson",
            email="bob.wilson@example.com",
            full_name="Bob Wilson",
            age=35,
            is_active=False
        )
    ]
    
    # Sample books
    sample_books = [
        BookBase(
            title="The Great Gatsby",
            author="F. Scott Fitzgerald",
            isbn="9780743273565",
            publication_year=1925,
            genre="Fiction",
            pages=180,
            language="en",
            description="A classic American novel set in the Jazz Age"
        ),
        BookBase(
            title="To Kill a Mockingbird",
            author="Harper Lee",
            isbn="9780061120084",
            publication_year=1960,
            genre="Fiction",
            pages=281,
            language="en",
            description="A story of racial injustice and childhood innocence"
        ),
        BookBase(
            title="1984",
            author="George Orwell",
            isbn="9780452284234",
            publication_year=1949,
            genre="Dystopian Fiction",
            pages=328,
            language="en",
            description="A dystopian social science fiction novel"
        ),
        BookBase(
            title="Le Petit Prince",
            author="Antoine de Saint-Exupéry",
            isbn="9782070413079",
            publication_year=1943,
            genre="Children's Literature",
            pages=96,
            language="fr",
            description="A poetic tale with watercolour illustrations"
        )
    ]
    
    with Session(engine) as session:
        # Create users
        for user_data in sample_users:
            user = User(**user_data.model_dump())
            session.add(user)
        
        # Create books
        for book_data in sample_books:
            book = Book(**book_data.model_dump())
            session.add(book)
        
        session.commit()
        logger.info("Database seeded successfully")


def main() -> None:
    """Main function to initialize database."""
    try:
        create_tables()
        seed_data()
        logger.info("Database initialization completed successfully")
    except Exception as e:
        logger.error("Failed to initialize database", error=str(e))
        raise


if __name__ == "__main__":
    main()

