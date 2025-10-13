from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .routers import books, borrowers, loans

app = FastAPI(title="Library Loan API")

app.add_middleware(
  CORSMiddleware,
  # allow_origins=[settings.cors_origins],
  allow_origins=["*"],
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

app.include_router(books.router)
app.include_router(borrowers.router)
app.include_router(loans.router)