from datetime import date, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..models import Book, Borrower, Loan

MAX_DAYS = 30

class LoanError(Exception):
  pass


def assert_can_borrow(db: Session, borrower_id: int, book_id: int, due_at: date):
  borrower = db.get(Borrower, borrower_id)
  if not borrower:
    raise LoanError("Borrower not found")

  book = db.get(Book, book_id)
  if not book:
    raise LoanError("Book not found")
  if book.stock <= 0:
    raise LoanError("Book out of stock")

  active = db.execute(select(Loan).where(Loan.borrower_id==borrower_id, Loan.status=="ACTIVE")).scalars().first()
  if active:
    raise LoanError("Borrower already has an active loan")

  today = date.today()
  if due_at < today:
    raise LoanError("Due date cannot be in the past")
  if due_at > today + timedelta(days=MAX_DAYS):
    raise LoanError("Loan duration cannot exceed 30 days")

  return borrower, book

def compute_flags(loan: Loan) -> tuple[bool, bool]:
  today = date.today()
  is_overdue = loan.status == "ACTIVE" and today > loan.due_at
  is_late = loan.returned_at is not None and loan.returned_at > loan.due_at
  return is_overdue, is_late