"""Database session management."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
from typing import Generator

from config.settings import settings
from database.base import Base


# Create engine
# For SQLite: use check_same_thread=False
# For PostgreSQL: use pool_pre_ping=True for connection health checks (useful for Render)
if "sqlite" in settings.DATABASE_URL.lower():
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False},
        echo=False  # Set to True for SQL query debugging
    )
else:
    # PostgreSQL configuration for production (Render)
    # Render's DATABASE_URL is in format: postgresql://user:password@host:port/dbname
    # Some versions might use postgres:// instead of postgresql://
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgres://"):
        # Convert postgres:// to postgresql:// for SQLAlchemy 2.x compatibility
        db_url = db_url.replace("postgres://", "postgresql://", 1)
    
    engine = create_engine(
        db_url,
        pool_pre_ping=True,  # Verify connections before using them (important for Render)
        pool_size=5,  # Connection pool size
        max_overflow=10,  # Maximum overflow connections
        pool_recycle=3600,  # Recycle connections after 1 hour (Render recommendation)
        echo=False  # Set to True for SQL query debugging
    )

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Initialize database tables."""
    Base.metadata.create_all(bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Dependency function for FastAPI to get database session.
    Yields a database session and closes it after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_db_session() -> Generator[Session, None, None]:
    """
    Context manager for database sessions.
    Use this in bot handlers for database operations.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

