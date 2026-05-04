from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import models
from models import LinkType
from schemas import LinkCreate


def list_links(db: Session, link_type: LinkType | None = None):
    """Return all links, newest first, optionally filtered by type."""
    q = db.query(models.Link).order_by(models.Link.created_at.desc())
    if link_type is not None:
        q = q.filter(models.Link.link_type == link_type)
    return q.all()


def get_link_by_id(db: Session, link_id: int) -> models.Link | None:
    return db.query(models.Link).filter(models.Link.id == link_id).first()


def create_link(db: Session, payload: LinkCreate) -> models.Link:
    link = models.Link(
        url=str(payload.url),
        link_type=payload.link_type,
    )
    db.add(link)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(link)
    return link
