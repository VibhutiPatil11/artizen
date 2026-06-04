# ArtiZen Backend API Documentation

Base URL: `/api`

Auth
- `POST /api/auth/register` — body: `{username,email,password}` -> create user, returns `access_token`.
- `POST /api/auth/login` — body: `{username,password}` -> returns `access_token`.

Artisans
- `POST /api/artisans/` — (JWT) create artisan profile: `{name,bio,location}`
- `GET /api/artisans/` — list artisans

Products
- `POST /api/products/` — (JWT) create product: `{artisan_id,title,category,material_cost,labor_hours,price}`
- `PUT /api/products/<id>` — (JWT) update product fields
- `DELETE /api/products/<id>` — (JWT) delete product
- `GET /api/products/` — list products

Analytics
- `GET /api/analytics/revenue_trends` — monthly revenue list
- `GET /api/analytics/monthly_sales` — monthly units sold
- `GET /api/analytics/top_products` — top selling products
- `GET /api/analytics/category_performance` — revenue by category

ML
- `backend/ml/train_price_model.py` — trains RandomForest for price recommendation, expects `data/price_training.csv` with columns `material_cost,labor_hours,category,price`.
- `backend/ml/forecast_demand.py` — trains simple linear demand forecast on `data/monthly_sales.csv`.
