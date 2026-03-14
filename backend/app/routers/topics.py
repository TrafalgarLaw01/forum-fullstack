from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.crud.topic import (
    create_topic,
    delete_topic,
    get_comment_count,
    get_topic,
    get_topics,
    update_topic,
)
from app.dependencies.auth import get_current_user
from app.dependencies.database import get_db
from app.models.user import User
from app.schemas.topic import (
    TopicCreate,
    TopicListResponse,
    TopicResponse,
    TopicUpdate,
)

router = APIRouter(prefix="/topics", tags=["topics"])


def _topic_to_response(db: Session, topic) -> TopicResponse:
    """Convert a Topic ORM object to TopicResponse with comment_count."""
    return TopicResponse(
        id=topic.id,
        title=topic.title,
        content=topic.content,
        category=topic.category,
        author_id=topic.author_id,
        created_at=topic.created_at,
        updated_at=topic.updated_at,
        comment_count=get_comment_count(db, topic.id),
    )


@router.get("", response_model=TopicListResponse)
def list_topics(
    category: str | None = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """List topics with optional category filter and pagination."""
    topics, total = get_topics(db, category=category, page=page, per_page=per_page)
    return TopicListResponse(
        items=[_topic_to_response(db, t) for t in topics],
        total=total,
        page=page,
        per_page=per_page,
    )


@router.get("/{topic_id}", response_model=TopicResponse)
def get_topic_detail(topic_id: int, db: Session = Depends(get_db)):
    """Get a single topic by ID."""
    topic = get_topic(db, topic_id)
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")
    return _topic_to_response(db, topic)


@router.post("", response_model=TopicResponse, status_code=status.HTTP_201_CREATED)
def create_new_topic(
    topic_data: TopicCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new topic. Requires authentication."""
    topic = create_topic(db, topic_data, author_id=current_user.id)
    return _topic_to_response(db, topic)


@router.put("/{topic_id}", response_model=TopicResponse)
def update_existing_topic(
    topic_id: int,
    topic_data: TopicUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update a topic. Only the author can update."""
    topic = get_topic(db, topic_id)
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")
    if topic.author_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not the topic author")

    updated = update_topic(db, topic, topic_data)
    return _topic_to_response(db, updated)


@router.delete("/{topic_id}", status_code=status.HTTP_200_OK)
def delete_existing_topic(
    topic_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete a topic. Author or admin can delete."""
    topic = get_topic(db, topic_id)
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")
    if topic.author_id != current_user.id and not current_user.is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")

    delete_topic(db, topic)
    return {"detail": "Topic deleted"}
