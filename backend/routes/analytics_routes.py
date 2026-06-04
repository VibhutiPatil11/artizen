from flask import Blueprint, jsonify
from sqlalchemy import func, text
from models import db, Sale, Product

bp = Blueprint('analytics', __name__, url_prefix='/api/analytics')


@bp.route('/revenue_trends')
def revenue_trends():
    # Returns monthly revenue aggregates (SQLite compatible)
    try:
        q = db.session.query(
            func.strftime('%Y-%m', Sale.sale_date).label('month'),
            func.sum(Sale.sale_price * Sale.quantity).label('revenue')
        ).group_by(func.strftime('%Y-%m', Sale.sale_date)).order_by('month')
        data = [{'month': r.month, 'revenue': float(r.revenue or 0)} for r in q]
    except Exception:
        data = []
    return jsonify({'revenue_trends': data})


@bp.route('/monthly_sales')
def monthly_sales():
    try:
        q = db.session.query(
            func.strftime('%Y-%m', Sale.sale_date).label('month'),
            func.sum(Sale.quantity).label('units')
        ).group_by(func.strftime('%Y-%m', Sale.sale_date)).order_by('month')
        data = [{'month': r.month, 'units': int(r.units or 0)} for r in q]
    except Exception:
        data = []
    return jsonify({'monthly_sales': data})


@bp.route('/top_products')
def top_products():
    try:
        q = db.session.query(Product.title, func.sum(Sale.quantity).label('sold')).join(Sale, Product.id == Sale.product_id).group_by(Product.title).order_by(func.sum(Sale.quantity).desc()).limit(10)
        data = [{'title': r.title, 'sold': int(r.sold or 0)} for r in q]
    except Exception:
        data = []
    return jsonify({'top_products': data})


@bp.route('/category_performance')
def category_performance():
    try:
        q = db.session.query(Product.category, func.sum(Sale.quantity * Sale.sale_price).label('revenue')).join(Sale, Product.id == Sale.product_id).group_by(Product.category)
        data = [{'category': r.category or 'Uncategorized', 'revenue': float(r.revenue or 0)} for r in q]
    except Exception:
        data = []
    return jsonify({'category_performance': data})
