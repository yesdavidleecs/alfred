from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, HttpUrl

from models import LinkType


class PostCreate(BaseModel):
    """Request body for creating a post."""

    title: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    content: Optional[str] = None


class PostRead(BaseModel):
    """Post as returned from the API (matches the ORM model)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    title: str
    content: Optional[str] = None
    created_at: datetime
    updated_at: datetime


class LinkCreate(BaseModel):
    """Request body for creating a link."""

    url: HttpUrl
    link_type: LinkType


class LinkRead(BaseModel):
    """Link as returned from the API (matches the ORM model)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    url: str
    link_type: LinkType
    created_at: datetime
    updated_at: datetime
