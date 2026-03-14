from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class CommentBase(BaseModel):
    content: str = Field(..., min_length=1)


class CommentCreate(CommentBase):
    topic_id: int
    parent_id: Optional[int] = None


class CommentUpdate(BaseModel):
    content: Optional[str] = Field(None, min_length=1)

    model_config = ConfigDict(extra="forbid")


class CommentResponse(BaseModel):
    id: int
    content: str
    topic_id: int
    author_id: int
    parent_id: Optional[int] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    author_username: str = ""

    model_config = ConfigDict(from_attributes=True)
