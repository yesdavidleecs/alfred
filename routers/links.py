from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from models import LinkType
from schemas import LinkCreate, LinkRead
from services import link_service

router = APIRouter(
    prefix="/links",
    tags=["links"],
)


@router.get("", response_model=list[LinkRead])
def list_links(
    link_type: LinkType | None = Query(None),
    db: Session = Depends(get_db),
):
    return link_service.list_links(db, link_type=link_type)


@router.get("/{link_id}", response_model=LinkRead)
def get_by_id(link_id: int, db: Session = Depends(get_db)):
    link = link_service.get_link_by_id(db, link_id)
    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")
    return link


@router.post("", response_model=LinkRead, status_code=201)
def create(payload: LinkCreate, db: Session = Depends(get_db)):
    try:
        return link_service.create_link(db, payload)
    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="A link with this URL already exists",
        )
