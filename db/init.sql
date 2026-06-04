-- PostgreSQL schema for ArtiZen
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  username VARCHAR(80) UNIQUE NOT NULL,
  email VARCHAR(120) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  is_artisan BOOLEAN DEFAULT FALSE
);

CREATE TABLE artisans (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  name VARCHAR(200) NOT NULL,
  bio TEXT,
  location VARCHAR(200),
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE products (
  id SERIAL PRIMARY KEY,
  artisan_id INTEGER REFERENCES artisans(id),
  title VARCHAR(200) NOT NULL,
  description TEXT,
  category VARCHAR(100),
  material_cost FLOAT DEFAULT 0,
  labor_hours FLOAT DEFAULT 0,
  price FLOAT DEFAULT 0,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE sales (
  id SERIAL PRIMARY KEY,
  product_id INTEGER REFERENCES products(id),
  quantity INTEGER DEFAULT 1,
  sale_price FLOAT NOT NULL,
  sale_date TIMESTAMP DEFAULT now()
);
