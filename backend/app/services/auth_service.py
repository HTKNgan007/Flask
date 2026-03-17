from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from ..models.user import User
from ..extensions import db


def register_user(username, email, password):
    if User.query.filter_by(email=email).first():
        return None, 'Email already exists'
    user = User(
        username=username,
        email=email,
        password_hash=generate_password_hash(password)
    )
    db.session.add(user)
    db.session.commit()
    return user, None


def login_user(email, password):
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return None, 'Invalid credentials'
    token = create_access_token(identity=str(user.id))
    return token, None
