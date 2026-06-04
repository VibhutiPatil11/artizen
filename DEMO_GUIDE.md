# 🎨 ArtiZen - Prototype Walkthrough

## ✅ What We Built

### 1. **Artisan Profile System** (Instagram-like)
- Registration: 2-step signup (account details → artisan profile)
- Login: Email + password authentication with JWT tokens
- Profile: Name, bio, location

### 2. **AI Price Recommendation Engine**
- Formula: `(Material Cost + Labor Hours × $25/hr) × Category Markup`
- Category multipliers:
  - Ceramics: 1.4x
  - Textiles: 1.5x
  - Jewelry: 2.0x
  - Woodwork: 1.6x
  - Metalwork: 1.8x
- Real-time price calculation as artisans create products

### 3. **Analytics Dashboard**
- Revenue trends (monthly)
- Category performance (pie chart)
- Monthly sales volume (bar chart)
- Pre-populated with 39 sample sales records

---

## 🚀 How to Run

### Terminal 1: Backend Server
```bash
cd backend
venv\Scripts\activate
python app.py
```
Runs on: http://127.0.0.1:5000

### Terminal 2: Frontend App
```bash
cd frontend
npm start
```
Runs on: http://localhost:3000

---

## 🔑 Demo Credentials (Pre-seeded)

**Artisan 1 - Ceramicist**
- Email: maya@artizen.com
- Password: password123

**Artisan 2 - Weaver**
- Email: alex@artizen.com
- Password: password123

**Artisan 3 - Jeweler**
- Email: priya@artizen.com
- Password: password123

---

## 📝 User Flow for Interview

### **Step 1: Login**
1. Click **"Login"** button in header
2. Use demo credentials above
3. Get redirected to Dashboard

### **Step 2: View Dashboard**
- See 3 charts with actual data:
  - Revenue trends line chart
  - Category performance pie chart
  - Monthly sales bar chart

### **Step 3: Browse Artisans**
- Click **"Artisans"** in nav
- See all 3 artisans with names and locations

### **Step 4: Browse Products**
- Click **"Products"** in nav
- See 9 products (3 ceramics, 3 textiles, 3 jewelry)
- Each shows title, category, price

### **Step 5: Create Product (The Star Feature!)**
1. Click **"+ Create"** button in nav (only visible when logged in)
2. Fill in product details:
   - Title: e.g., "Handmade Bowl"
   - Description
   - Category
   - **Material Cost**: e.g., $10
   - **Labor Hours**: e.g., 4
3. **🤖 AI Price shows LIVE**:
   - Base cost calculation
   - Markup percentage
   - **Recommended price** in green
4. Click **"✨ Create Product"**
5. Product is saved with AI-recommended price

---

## 💡 Key Interview Talking Points

1. **Full-Stack Integration**
   - React frontend ↔ Flask backend
   - JWT authentication for secure APIs
   - SQLite database (SQLAlchemy ORM)

2. **AI Price Recognition**
   - Considers: material cost, labor hours, category
   - Real-time calculation with visual feedback
   - Helps artisans price products optimally

3. **Analytics Dashboard**
   - Pre-populated with realistic data
   - Recharts visualizations (professional appearance)
   - Shows insights about sales by category and month

4. **User Experience**
   - Clean, modern UI with Tailwind CSS
   - Error handling and loading states
   - Responsive design (mobile-friendly)
   - OAuth-style auth flow (registration → profile)

5. **Production-Ready Patterns**
   - Environment variables (.env)
   - Input validation
   - API documentation (API_DOCS.md)
   - Seed data script for demos
   - CORS enabled for cross-origin requests

---

## 📦 Tech Stack Summary

**Frontend:**
- React 18.2.0
- React Router 6.11.2
- Tailwind CSS 3.4.8
- Recharts 2.4.3 (data visualization)
- Axios 1.4.0

**Backend:**
- Flask 2.2.5
- Flask-SQLAlchemy 3.0.3
- Flask-JWT-Extended 4.4.4
- Flask-CORS 4.0.0
- passlib + pbkdf2_sha256 (password hashing)

**Database:**
- SQLite (development)
- PostgreSQL (production-ready connection string in .env)

---

## 🎬 Demo Sequence (3-5 minutes)

1. **Start both servers** (backend + frontend)
2. **Login** with demo credentials
3. **Show Dashboard** → "See real sales data from 3 artisans"
4. **Browse Artisans** → "User profiles like Instagram"
5. **Browse Products** → "All 9 items with AI pricing"
6. **Create New Product** → "Watch AI calculate price in real-time"
7. **Show code** → Highlight AI pricing formula and API endpoints

---

## 🛠️ File Structure

```
ArtiZen/
├── backend/
│   ├── app.py                    # Flask app factory
│   ├── models.py                 # SQLAlchemy models
│   ├── auth.py                   # Password hashing & JWT
│   ├── routes/
│   │   ├── auth_routes.py       # Login/Register endpoints
│   │   ├── artisan_routes.py    # Artisan CRUD
│   │   ├── product_routes.py    # Product CRUD
│   │   └── analytics_routes.py  # Dashboard data
│   ├── seed.py                   # Demo data population
│   └── requirements-server.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Routing & navigation
│   │   ├── pages/
│   │   │   ├── Login.jsx        # Login form
│   │   │   ├── Register.jsx     # Registration (2-step)
│   │   │   ├── Dashboard.jsx    # Analytics charts
│   │   │   ├── Artisans.jsx     # Artisan list
│   │   │   ├── Products.jsx     # Product list
│   │   │   └── CreateProduct.jsx # Product creation + AI pricing
│   │   └── api.js               # API client
│   └── package.json
│
├── API_DOCS.md                   # Endpoint documentation
└── README.md
```

---

## 🎯 Why This Works for Interview

✅ **Shows Full-Stack Skills**: Frontend, backend, database, authentication
✅ **AI Feature**: Real-time price recommendation (impresses with logic)
✅ **Real Data**: 39 sales records → dashboard shows meaningful analytics
✅ **Professional UX**: Clean UI, error handling, loading states
✅ **Demo-Ready**: One command to seed data, clean flow
✅ **Scalable**: JWT auth, API documentation, environment config

---

## 📚 Next Steps (Beyond MVP)

- Add admin panel for analytics insights
- Implement demand forecasting endpoint
- Add review/rating system
- Profile editing
- Search & filtering products
- Email notifications
- Payment integration

---

**Built for Prototype Presentation** ✨
