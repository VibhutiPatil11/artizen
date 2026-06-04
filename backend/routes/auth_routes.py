from flask import Blueprint, request, jsonify
from models import db, User
from auth import hash_password, verify_password, create_tokens

bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    if not (username and email and password):
        return jsonify({'msg': 'Missing fields'}), 400
    if User.query.filter((User.username == username) | (User.email == email)).first():
        return jsonify({'msg': 'User exists'}), 400
    user = User(username=username, email=email, password_hash=hash_password(password))
    db.session.add(user)
    db.session.commit()
    tokens = create_tokens({'id': user.id, 'username': user.username})
    return jsonify({'user': {'id': user.id, 'username': user.username, 'email': user.email}, **tokens}), 201


@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    if not (username and password):
        return jsonify({'msg': 'Missing fields'}), 400
    user = User.query.filter_by(username=username).first()
    if not user or not verify_password(password, user.password_hash):
        return jsonify({'msg': 'Invalid credentials'}), 401
    tokens = create_tokens({'id': user.id, 'username': user.username})
    return jsonify({'user': {'id': user.id, 'username': user.username, 'email': user.email}, **tokens})
