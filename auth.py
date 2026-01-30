from flask import Blueprint, request, jsonify
from models import db, User
from passlib.hash import pbkdf2_sha256
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify(msg='username and password required'), 400
    
    if User.query.filter_by(username=username).first():
        return jsonify(msg='username already exists'), 409
    
    user = User(username=username, password_hash=pbkdf2_sha256.hash(password))
    db.session.add(user)
    db.session.commit()
    
    return jsonify(msg='user created successfully', username=username), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify(msg='username and password required'), 400
    
    user = User.query.filter_by(username=username).first()
    if not user or not pbkdf2_sha256.verify(password, user.password_hash):
        return jsonify(msg='invalid credentials'), 401
    
    access_token = create_access_token(identity=user.id)
    return jsonify(access_token=access_token, username=username), 200


@auth_bp.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return jsonify(msg='user not found'), 404
    
    return jsonify(id=user.id, username=user.username, msg='access granted'), 200