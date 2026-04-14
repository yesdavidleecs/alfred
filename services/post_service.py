from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import models
from schemas import PostCreate


def list_posts(db: Session):
    """Return all posts, newest first."""
    return (
        db.query(models.Post)
        .order_by(models.Post.created_at.desc())
        .all()
    )


def get_post_by_id(db: Session, post_id: int) -> models.Post | None:
    return db.query(models.Post).filter(models.Post.id == post_id).first()


def get_post_by_slug(db: Session, slug: str) -> models.Post | None:
    return db.query(models.Post).filter(models.Post.slug == slug).first()


def create_post(db: Session, payload: PostCreate) -> models.Post:
    post = models.Post(
        title=payload.title,
        slug=payload.slug,
        content=payload.content,
    )
    db.add(post)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(post)
    return post
