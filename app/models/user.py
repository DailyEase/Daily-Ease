from ..extensions import db

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    phone_number = db.Column(db.String(20))
    role = db.Column(db.Enum("consumer", "seller", name="role_enum"), default="consumer")

    state = db.Column(db.String(100))
    city = db.Column(db.String(100), index=True)
    area = db.Column(db.String(100), index=True)
    pincode = db.Column(db.String(10))