from flask import Flask
from .extensions import db, jwt, migrate
from .config import config_map
from .middlewares.error_handler import register_error_handlers
from .routes.auth_routes import auth_bp
from .routes.user_routes import user_bp


def create_app(env='development'):
    app = Flask(__name__)
    app.config.from_object(config_map[env])

    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(user_bp, url_prefix='/api/users')

    register_error_handlers(app)
    return app
