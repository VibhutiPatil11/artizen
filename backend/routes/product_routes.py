from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Product

bp = Blueprint('products', __name__, url_prefix='/api/products')


@bp.route('/', methods=['POST'])
@jwt_required()
def create_product():
    data = request.get_json() or {}
    artisan_id = data.get('artisan_id')
    title = data.get('title')
    category = data.get('category')
    material_cost = float(data.get('material_cost', 0))
    labor_hours = float(data.get('labor_hours', 0))
    price = float(data.get('price', 0))
    if not (artisan_id and title):
        return jsonify({'msg': 'Missing fields'}), 400
    p = Product(artisan_id=artisan_id, title=title, category=category, material_cost=material_cost, labor_hours=labor_hours, price=price)
    db.session.add(p)
    db.session.commit()
    return jsonify({'product': {'id': p.id, 'title': p.title}}), 201


@bp.route('/<int:product_id>', methods=['PUT'])
@jwt_required()
def update_product(product_id):
    data = request.get_json() or {}
    p = Product.query.get_or_404(product_id)
    for k in ['title', 'category', 'material_cost', 'labor_hours', 'price']:
        if k in data:
            setattr(p, k, data[k])
    db.session.commit()
    return jsonify({'product': {'id': p.id, 'title': p.title}})


@bp.route('/<int:product_id>', methods=['DELETE'])
@jwt_required()
def delete_product(product_id):
    p = Product.query.get_or_404(product_id)
    db.session.delete(p)
    db.session.commit()
    return jsonify({'msg': 'deleted'})


@bp.route('/', methods=['GET'])
def list_products():
    products = Product.query.all()
    out = []
    for p in products:
        out.append({'id': p.id, 'title': p.title, 'category': p.category, 'material_cost': p.material_cost, 'labor_hours': p.labor_hours, 'price': p.price})
    return jsonify({'products': out})
