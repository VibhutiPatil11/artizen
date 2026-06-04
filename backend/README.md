# ArtiZen Backend

Flask REST API, SQLAlchemy models, JWT authentication, ML training scripts.

Run locally:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL=postgresql://user:pass@localhost:5432/artizen
flask db upgrade
python app.py
```

API endpoints are under `/api/` (see `routes/`)
