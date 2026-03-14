from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import get_settings

settings = get_settings()

# SQLAlchemy engine — sync, for local dev with psycopg2
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,  # Log SQL when DEBUG=True
    pool_pre_ping=True,   # Verify connections are alive before use
)

# Session factory — one session per request via get_db() dependency
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


class Base(DeclarativeBase):
    """Declarative base for all ORM models."""
    pass
