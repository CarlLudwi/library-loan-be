from sqlalchemy import Integer, String, Text, Date, CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .db import Base
from datetime import date
from typing import Optional

class Book(Base):
  __tablename__ = "books"
  id: Mapped[int] = mapped_column(Integer, primary_key=True)
  title: Mapped[str] = mapped_column(Text, nullable=False)
  isbn: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
  stock: Mapped[int] = mapped_column(Integer, nullable=False)

  loans: Mapped[list["Loan"]] = relationship(back_populates="book")

class Borrower(Base):
  __tablename__ = "borrowers"
  id: Mapped[int] = mapped_column(Integer, primary_key=True)
  id_card_number: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
  name: Mapped[str] = mapped_column(Text, nullable=False)
  email: Mapped[str] = mapped_column(Text, unique=True, nullable=False)

  loans: Mapped[list["Loan"]] = relationship(back_populates="borrower")

class Loan(Base):
  __tablename__ = "loans"
  id: Mapped[int] = mapped_column(Integer, primary_key=True)
  borrower_id: Mapped[int] = mapped_column(ForeignKey("borrowers.id", ondelete="CASCADE"))
  book_id: Mapped[int] = mapped_column(ForeignKey("books.id", ondelete="RESTRICT"))
  borrowed_at: Mapped[date] = mapped_column(Date, nullable=False)
  due_at: Mapped[date] = mapped_column(Date, nullable=False)
  returned_at: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
  status: Mapped[str] = mapped_column(String(10), nullable=False, default="ACTIVE")

  __table_args__ = (
    CheckConstraint("due_at <= borrowed_at + INTERVAL '30 days'", name="loan_duration_max"),
  )

  borrower: Mapped[Borrower] = relationship(back_populates="loans")
  book: Mapped[Book] = relationship(back_populates="loans")