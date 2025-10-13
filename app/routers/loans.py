from fastapi import APIRouter, Depends, HTTPException
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..db import get_session
from .. import models, schemas
from ..services.loan_rules import assert_can_borrow, compute_flags, LoanError

router = APIRouter(prefix="/loans", tags=["loans"])

@router.post("", response_model=schemas.LoanOut)
def create_loan(payload: schemas.LoanCreate, db: Session = Depends(get_session)):
  try:
    _, book = assert_can_borrow(db, payload.borrower_id, payload.book_id, payload.due_at)
  except LoanError as e:
    raise HTTPException(400, str(e))

  loan = models.Loan(
    borrower_id=payload.borrower_id,
    book_id=payload.book_id,
    borrowed_at=date.today(),
    due_at=payload.due_at,
    status="ACTIVE",
  )
  book.stock -= 1
  db.add(loan)
  db.commit()
  db.refresh(loan)

  is_overdue, is_late = compute_flags(loan)
  return schemas.LoanOut.model_validate({
    **loan.__dict__,
    "is_overdue": is_overdue,
    "is_late": is_late,
  })

@router.post("/{loan_id}/return", response_model=schemas.LoanOut)
def return_loan(loan_id: int, db: Session = Depends(get_session)):
  loan = db.get(models.Loan, loan_id)
  if not loan:
    raise HTTPException(404, "Loan not found")
  if loan.status == "RETURNED":
    raise HTTPException(400, "Loan already returned")

  loan.returned_at = date.today()
  loan.status = "RETURNED"

  book = db.get(models.Book, loan.book_id)
  book.stock += 1

  db.commit()
  db.refresh(loan)

  is_overdue, is_late = compute_flags(loan)
  return schemas.LoanOut.model_validate({
    **loan.__dict__,
    "is_overdue": is_overdue,
    "is_late": is_late,
  })

@router.get("", response_model=list[schemas.LoanOut])
def list_loans(db: Session = Depends(get_session)):
  loans = db.execute(select(models.Loan)).scalars().all()
  out = []
  for loan in loans:
    is_overdue, is_late = compute_flags(loan)
    item = schemas.LoanOut.model_validate({
      **loan.__dict__,
      "is_overdue": is_overdue,
      "is_late": is_late,
    })
    out.append(item)
  return out