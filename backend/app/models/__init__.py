from app.database import Base  # noqa: F401
from app.models.user import User  # noqa: F401
from app.models.topic import Topic  # noqa: F401
from app.models.comment import Comment  # noqa: F401

# Re-export all models so Alembic can discover them via a single import.
# Usage: from app.models import Base, User, Topic, Comment
