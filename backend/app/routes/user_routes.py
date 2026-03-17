from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from ..services.user_service import get_all_users, get_user_by_id
from ..schemas.user_schema import UserSchema

user_bp = Blueprint('users', __name__)
user_schema = UserSchema()
users_schema = UserSchema(many=True)

@user_bp.get('/')
@jwt_required()
def list_users():
    users = get_all_users()
    return jsonify(users_schema.dump(users)), 200

@user_bp.get('/<int:user_id>')
@jwt_required()
def get_user(user_id):
    user = get_user_by_id(user_id)
    return jsonify(user_schema.dump(user)), 200
