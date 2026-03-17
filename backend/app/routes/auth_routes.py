from flask import Blueprint, request, jsonify
from ..schemas.user_schema import RegisterSchema, LoginSchema
from ..services.auth_service import register_user, login_user

auth_bp = Blueprint('auth', __name__)

@auth_bp.post('/register')
def register():
    data = RegisterSchema().load(request.json)
    user, err = register_user(**data)
    if err:
        return jsonify({'error': err}), 400
    return jsonify({'message': 'User created'}), 201

@auth_bp.post('/login')
def login():
    data = LoginSchema().load(request.json)
    token, err = login_user(data['email'], data['password'])
    if err:
        return jsonify({'error': err}), 401
    return jsonify({'access_token': token}), 200
