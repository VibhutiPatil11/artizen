from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Artisan, User

bp = Blueprint('artisans', __name__, url_prefix='/api/artisans')


@bp.route('/', methods=['POST'])
@jwt_required()
def create_artisan():
    identity = get_jwt_identity()
    data = request.get_json() or {}
    name = data.get('name')
    bio = data.get('bio')
    location = data.get('location')
    if not name:
        return jsonify({'msg': 'Name required'}), 400
    artisan = Artisan(user_id=identity['id'], name=name, bio=bio, location=location)
    db.session.add(artisan)
    db.session.commit()
    return jsonify({'artisan': {'id': artisan.id, 'name': artisan.name}}), 201


@bp.route('/', methods=['GET'])
def list_artisans():
    artisans = Artisan.query.all()
    out = [{'id': a.id, 'name': a.name, 'bio': a.bio, 'location': a.location} for a in artisans]
    return jsonify({'artisans': out})
