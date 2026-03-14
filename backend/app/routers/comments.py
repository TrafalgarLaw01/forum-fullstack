from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.crud.comment import (
    create_comment,
    delete_comment,
    get_comment,
    get_comments_by_topic,
    update_comment,
)
from app.crud.topic import get_topic
from app.dependencies.auth import get_current_user
from app.dependencies.database import get_db
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentResponse, CommentUpdate

router = APIRouter(prefix="/comments", tags=["comments"])


def _comment_to_response(comment) -> CommentResponse:
    """Convert a Comment ORM object to CommentResponse with author_username."""
    return CommentResponse(
        id=comment.id,
        content=comment.content,
        topic_id=comment.topic_id,
        author_id=comment.author_id,
        parent_id=comment.parent_id,
        created_at=comment.created_at,
        updated_at=comment.updated_at,
        author_username=comment.author.username if comment.author else "",
    )


@router.get("", response_model=list[CommentResponse])
def list_comments(
    topic_id: int = Query(..., description="Topic ID to get comments for"),
    db: Session = Depends(get_db),
):
    """List all comments for a given topic."""
    # Verify topic exists
    if not get_topic(db, topic_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")

    comments = get_comments_by_topic(db, topic_id)
    return [_comment_to_response(c) for c in comments]


@router.post("", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
def create_new_comment(
    comment_data: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new comment on a topic. Requires authentication."""
    # Verify topic exists
    if not get_topic(db, comment_data.topic_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")

    # Verify parent comment exists (if replying)
    if comment_data.parent_id:
        parent = get_comment(db, comment_data.parent_id)
        if not parent:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Parent comment not found"
            )
        if parent.topic_id != comment_data.topic_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Parent comment belongs to a different topic",
            )

    comment = create_comment(db, comment_data, author_id=current_user.id)
    # Reload to get author relationship
    db.refresh(comment)
    return _comment_to_response(comment)


@router.put("/{comment_id}", response_model=CommentResponse)
def update_existing_comment(
    comment_id: int,
    comment_data: CommentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update a comment. Only the author can update."""
    comment = get_comment(db, comment_id)
    if not comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    if comment.author_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Not the comment author"
        )

    updated = update_comment(db, comment, comment_data)
    return _comment_to_response(updated)


@router.delete("/{comment_id}", status_code=status.HTTP_200_OK)
def delete_existing_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete a comment. Author or admin can delete."""
    comment = get_comment(db, comment_id)
    if not comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    if comment.author_id != current_user.id and not current_user.is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")

    delete_comment(db, comment)
    return {"detail": "Comment deleted"}
