from flask import Flask
from app.routes.auth_routes import auth_bp
from app.routes.user_routes import user_bp
from app.routes.order_routes import order_bp
from app.routes.review_routes import review_bp
from app.routes.seller_routes import seller_bp
from app.extensions import db, jwt

app = Flask(__name__)

app.config.from_object("config.Config")

# Initialize extensions
db.init_app(app)
jwt.init_app(app)

# Register routes
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(order_bp)
app.register_blueprint(review_bp)
app.register_blueprint(seller_bp)

# Create tables
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)