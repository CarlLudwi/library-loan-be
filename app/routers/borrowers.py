from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_session
from .. import models, schemas

router = APIRouter(prefix="/borrowers", tags=["borrowers"])

@router.post("", response_model=schemas.BorrowerOut)
def create_borrower(payload: schemas.BorrowerCreate, db: Session = Depends(get_session)):
  borrower = models.Borrower(**payload.model_dump())
  db.add(borrower)
  db.commit()
  db.refresh(borrower)
  return borrower

@router.get("", response_model=list[schemas.BorrowerOut])
def list_borrowers(db: Session = Depends(get_session)):
  return db.query(models.Borrower).all()