from pydantic import BaseModel, EmailStr, field_validator
from datetime import date
from typing import Optional

class BookCreate(BaseModel):
  title: str
  isbn: str
  stock: int

class BookOut(BaseModel):
  id: int
  title: str
  isbn: str
  stock: int
  class Config: from_attributes = True

class BorrowerCreate(BaseModel):
  id_card_number: str
  name: str
  email: EmailStr

class BorrowerOut(BaseModel):
  id: int
  id_card_number: str
  name: str
  email: EmailStr
  class Config: from_attributes = True

class LoanCreate(BaseModel):
  borrower_id: int
  book_id: int
  due_at: date

  @field_validator("due_at")
  @classmethod
  def limit_30_days(cls, v: date, values):
    return v

class LoanOut(BaseModel):
  id: int
  borrower_id: int
  book_id: int
  borrowed_at: date
  due_at: date
  returned_at: Optional[date]
  status: str
  is_overdue: bool
  is_late: bool
  class Config: 
    from_attributes = True