from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import PostCreate, PostRead
from services import post_service

router = APIRouter(
    prefix="/posts",
    tags=["posts"],
)

@router.get("", response_model=list[PostRead])
def list_posts(db: Session = Depends(get_db)):
    return post_service.list_posts(db)

@router.get("/slug/{slug}", response_model=PostRead)
def get_by_slug(slug: str, db: Session = Depends(get_db)):
    post = post_service.get_post_by_slug(db, slug)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.get("/{post_id}", response_model=PostRead)
def get_by_id(post_id: int, db: Session = Depends(get_db)):
    post = post_service.get_post_by_id(db, post_id)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.post("", response_model=PostRead, status_code=201)
def create(payload: PostCreate, db: Session = Depends(get_db)):
    try:
        return post_service.create_post(db, payload)
    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="A post with this slug already exists",
        )