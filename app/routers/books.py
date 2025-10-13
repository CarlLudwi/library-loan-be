from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_session
from .. import models, schemas

router = APIRouter(prefix="/books", tags=["books"])

@router.post("", response_model=schemas.BookOut)
def create_book(payload: schemas.BookCreate, db: Session = Depends(get_session)):
  book = models.Book(**payload.model_dump())
  db.add(book)
  db.commit()
  db.refresh(book)
  return book

@router.get("", response_model=list[schemas.BookOut])
def list_books(db: Session = Depends(get_session)):
  return db.query(models.Book).all()

@router.get("/{book_id}", response_model=schemas.BookOut)
def get_book(book_id: int, db: Session = Depends(get_session)):
  book = db.get(models.Book, book_id)
  if not book:
    raise HTTPException(404, "Book not found")
  return book

@router.patch("/{book_id}", response_model=schemas.BookOut)
def update_book(book_id: int, payload: schemas.BookCreate, db: Session = Depends(get_session)):
  book = db.get(models.Book, book_id)
  if not book:
   raise HTTPException(404, "Book not found")
  for k, v in payload.model_dump().items():
    setattr(book, k, v)
  db.commit()
  db.refresh(book)
  return book