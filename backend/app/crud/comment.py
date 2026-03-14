from sqlalchemy.orm import Session

from app.models.comment import Comment
from app.schemas.comment import CommentCreate, CommentUpdate


def create_comment(db: Session, comment_data: CommentCreate, author_id: int) -> Comment:
    db_comment = Comment(
        content=comment_data.content,
        topic_id=comment_data.topic_id,
        author_id=author_id,
        parent_id=comment_data.parent_id,
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def get_comments_by_topic(db: Session, topic_id: int) -> list[Comment]:
    """Get all comments for a topic, ordered by creation date."""
    return (
        db.query(Comment)
        .filter(Comment.topic_id == topic_id)
        .order_by(Comment.created_at.asc())
        .all()
    )


def get_comment(db: Session, comment_id: int) -> Comment | None:
    return db.query(Comment).filter(Comment.id == comment_id).first()


def update_comment(db: Session, db_comment: Comment, comment_data: CommentUpdate) -> Comment:
    """Update only the fields that were provided."""
    update_data = comment_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_comment, field, value)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def delete_comment(db: Session, db_comment: Comment) -> None:
    db.delete(db_comment)
    db.commit()
