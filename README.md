# ArtiZen — AI-Powered Digital Artisan Marketplace

This repository contains a full-stack application scaffold for ArtiZen: a digital marketplace for artisans with AI pricing recommendations and analytics.

Structure:
- `backend/` — Flask REST API, models, ML training
- `frontend/` — React + Tailwind UI with Recharts
- `db/` — PostgreSQL schema

Quick start (backend):

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
set DATABASE_URL=postgresql://user:pass@localhost:5432/artizen
python app.py
```

Quick start (frontend):

```
cd frontend
npm install
npm start
```

See `backend/README.md` and `frontend/README.md` for more details.
