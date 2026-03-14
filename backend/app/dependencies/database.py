from collections.abc import Generator

from sqlalchemy.orm import Session

from app.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """Yield a database session per request, ensuring cleanup."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
