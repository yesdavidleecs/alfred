from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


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
