# Backend (FastAPI, CV, WebSocket)

## Setup
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up PostgreSQL and Redis (see below).
4. Run the backend:
   ```bash
   uvicorn app.main:app --reload
   ```

## Environment Variables
- `DATABASE_URL` — PostgreSQL connection string
- `REDIS_URL` — Redis connection string

## Structure
- `app/` — Main FastAPI app, CV pipeline, models
- `requirements.txt` — Python dependencies
