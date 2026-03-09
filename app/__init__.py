from flask import Flask
from config import Config
from .extensions import db, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)

    from .routes.auth_routes import auth_bp
    from .routes.user_routes import user_bp
    from .routes.seller_routes import seller_bp
    from .routes.order_routes import order_bp
    from .routes.review_routes import review_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(user_bp, url_prefix="/user")
    app.register_blueprint(seller_bp, url_prefix="/sellers")
    app.register_blueprint(order_bp, url_prefix="/orders")
    app.register_blueprint(review_bp, url_prefix="/reviews")

    with app.app_context():
        db.create_all()

    return app