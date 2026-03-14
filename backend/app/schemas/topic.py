from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class CategoryEnum(str, Enum):
    general = "general"
    technology = "technology"
    off_topic = "off-topic"
    announcements = "announcements"
    help = "help"


class TopicBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    content: str = Field(..., min_length=1)
    category: CategoryEnum


class TopicCreate(TopicBase):
    pass


class TopicUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=200)
    content: Optional[str] = Field(None, min_length=1)
    category: Optional[CategoryEnum] = None

    model_config = ConfigDict(extra="forbid")


class TopicResponse(TopicBase):
    id: int
    author_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    comment_count: int = 0

    model_config = ConfigDict(from_attributes=True)


class TopicDetailResponse(TopicResponse):
    """Extended response with author info for detail view."""
    author_username: str = ""


class TopicListResponse(BaseModel):
    items: list[TopicResponse]
    total: int
    page: int
    per_page: int
