from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.topic import Topic
from app.models.comment import Comment
from app.schemas.topic import TopicCreate, TopicUpdate


def create_topic(db: Session, topic_data: TopicCreate, author_id: int) -> Topic:
    db_topic = Topic(
        title=topic_data.title,
        content=topic_data.content,
        category=topic_data.category.value,
        author_id=author_id,
    )
    db.add(db_topic)
    db.commit()
    db.refresh(db_topic)
    return db_topic


def get_topics(
    db: Session,
    category: str | None = None,
    page: int = 1,
    per_page: int = 20,
) -> tuple[list[Topic], int]:
    """Return paginated topics with total count."""
    query = db.query(Topic)

    if category:
        query = query.filter(Topic.category == category)

    total = query.count()
    topics = (
        query.order_by(Topic.created_at.desc())
        .offset((page - 1) * per_page)
        .limit(per_page)
        .all()
    )
    return topics, total


def get_topic(db: Session, topic_id: int) -> Topic | None:
    return db.query(Topic).filter(Topic.id == topic_id).first()


def update_topic(db: Session, db_topic: Topic, topic_data: TopicUpdate) -> Topic:
    """Update only the fields that were provided."""
    update_data = topic_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if field == "category" and value is not None:
            value = value.value  # Convert Enum to string
        setattr(db_topic, field, value)
    db.commit()
    db.refresh(db_topic)
    return db_topic


def delete_topic(db: Session, db_topic: Topic) -> None:
    db.delete(db_topic)
    db.commit()


def get_comment_count(db: Session, topic_id: int) -> int:
    """Get the total comment count for a topic."""
    return db.query(func.count(Comment.id)).filter(Comment.topic_id == topic_id).scalar() or 0
