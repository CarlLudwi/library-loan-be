from app.db import SessionLocal
from app.models import Book, Borrower


db = SessionLocal()
try:
  if not db.query(Book).first():
    db.add_all([
      Book(title="Clean Code", isbn="9780132350884", stock=3),
      Book(title="Design Patterns", isbn="9780201633610", stock=2),
    ])
  if not db.query(Borrower).first():
    db.add_all([
      Borrower(id_card_number="ID001", name="test 1", email="test1@example.com"),
      Borrower(id_card_number="ID002", name="test 2", email="test2@example.com"),
    ])
  db.commit()
finally:
  db.close()