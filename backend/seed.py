"""
Seed script to populate demo data for ArtiZen marketplace
Run: python seed.py
"""

import sys
from datetime import datetime, timedelta
from app import create_app, db
from models import User, Artisan, Product, Sale
from auth import hash_password
import random

app = create_app()

def seed_database():
    """Populate database with sample artisans, products, and sales"""
    with app.app_context():
        # Clear existing data
        Sale.query.delete()
        Product.query.delete()
        Artisan.query.delete()
        User.query.delete()
        db.session.commit()
        print("✓ Cleared existing data")

        # Sample artisans with users
        artisans_data = [
            {
                "username": "maya_pottery",
                "email": "maya@artizen.com",
                "password": "password123",
                "artisan_name": "Maya Ceramics",
                "bio": "Hand-thrown pottery artist, 8 years experience",
                "location": "Mumbai, India"
            },
            {
                "username": "alex_textiles",
                "email": "alex@artizen.com",
                "password": "password123",
                "artisan_name": "Alex Weaves",
                "bio": "Traditional handloom weaving, sustainable materials",
                "location": "Jaipur, India"
            },
            {
                "username": "priya_jewelry",
                "email": "priya@artizen.com",
                "password": "password123",
                "artisan_name": "Priya Designs",
                "bio": "Contemporary silver jewelry with gemstones",
                "location": "Bangalore, India"
            }
        ]

        artisans = []
        for data in artisans_data:
            user = User(
                username=data["username"],
                email=data["email"],
                password_hash=hash_password(data["password"]),
                is_artisan=True
            )
            db.session.add(user)
            db.session.flush()

            artisan = Artisan(
                user_id=user.id,
                name=data["artisan_name"],
                bio=data["bio"],
                location=data["location"]
            )
            db.session.add(artisan)
            artisans.append(artisan)

        db.session.commit()
        print(f"✓ Created {len(artisans)} artisans")

        # Sample products
        products_data = [
            # Maya's ceramics
            {
                "artisan_idx": 0,
                "title": "Hand-thrown Coffee Mug",
                "description": "Unique ceramic coffee mug with glaze finish",
                "category": "Ceramics",
                "material_cost": 5,
                "labor_hours": 3
            },
            {
                "artisan_idx": 0,
                "title": "Ceramic Serving Bowl",
                "description": "Large serving bowl for pasta or salads",
                "category": "Ceramics",
                "material_cost": 8,
                "labor_hours": 4
            },
            {
                "artisan_idx": 0,
                "title": "Decorative Vase",
                "description": "Tall vase with hand-painted patterns",
                "category": "Ceramics",
                "material_cost": 10,
                "labor_hours": 5
            },
            # Alex's textiles
            {
                "artisan_idx": 1,
                "title": "Hand-woven Scarf",
                "description": "Cotton scarf with traditional patterns",
                "category": "Textiles",
                "material_cost": 6,
                "labor_hours": 6
            },
            {
                "artisan_idx": 1,
                "title": "Yoga Mat Cover",
                "description": "Eco-friendly handloom cover",
                "category": "Textiles",
                "material_cost": 7,
                "labor_hours": 4
            },
            {
                "artisan_idx": 1,
                "title": "Decorative Wall Hanging",
                "description": "Tapestry with geometric patterns",
                "category": "Textiles",
                "material_cost": 15,
                "labor_hours": 8
            },
            # Priya's jewelry
            {
                "artisan_idx": 2,
                "title": "Silver Necklace",
                "description": "Delicate silver chain with moonstone pendant",
                "category": "Jewelry",
                "material_cost": 12,
                "labor_hours": 2
            },
            {
                "artisan_idx": 2,
                "title": "Beaded Bracelet",
                "description": "Handcrafted with semi-precious stones",
                "category": "Jewelry",
                "material_cost": 8,
                "labor_hours": 2
            },
            {
                "artisan_idx": 2,
                "title": "Statement Earrings",
                "description": "Bold silver earrings with turquoise",
                "category": "Jewelry",
                "material_cost": 10,
                "labor_hours": 1.5
            },
        ]

        products = []
        for data in products_data:
            product = Product(
                artisan_id=artisans[data["artisan_idx"]].id,
                title=data["title"],
                description=data["description"],
                category=data["category"],
                material_cost=data["material_cost"],
                labor_hours=data["labor_hours"],
                price=0  # Will be calculated
            )
            # Simple AI price formula: (material + labor*hourly_rate) * markup
            hourly_rate = 25  # $25/hour labor rate
            category_markup = {
                "Ceramics": 1.4,
                "Textiles": 1.5,
                "Jewelry": 2.0
            }
            markup = category_markup.get(data["category"], 1.5)
            product.price = round((data["material_cost"] + data["labor_hours"] * hourly_rate) * markup, 2)
            
            db.session.add(product)
            products.append(product)

        db.session.commit()
        print(f"✓ Created {len(products)} products with AI pricing")

        # Sample sales (for dashboard analytics)
        sales_data = []
        for i in range(12):  # Last 12 months
            for product in random.sample(products, k=random.randint(2, 4)):
                sale = Sale(
                    product_id=product.id,
                    quantity=random.randint(1, 3),
                    sale_price=product.price,
                    sale_date=datetime.now() - timedelta(days=30*i + random.randint(0, 25))
                )
                db.session.add(sale)
                sales_data.append(sale)

        db.session.commit()
        print(f"✓ Created {len(sales_data)} sample sales (for analytics)")
        
        print("\n✅ Database seeded successfully!")
        print("\nSample Login Credentials:")
        for data in artisans_data:
            print(f"  • {data['email']} / {data['password']}")

if __name__ == "__main__":
    seed_database()
