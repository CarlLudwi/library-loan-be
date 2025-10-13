# Library Loan API (FastAPI)

## Quick Start (Host API + Docker DB)
```bash
# Start Postgres
docker compose up -d db

# Create venv and install deps
python -m venv .venv
. .venv/Scripts/activate # Windows
pip install -e .

# Alembic migrations
alembic revision --autogenerate -m "init"
alembic upgrade head

# Seed sample data (optional)
python scripts/seed.py

# Run API
uvicorn app.main:app --reload --port 8000