from ..extensions import db

class SellerProfile(db.Model):
    __tablename__ = "seller_profiles"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    service_type = db.Column(db.String(100), index=True)
    description = db.Column(db.Text)
    hourly_rate = db.Column(db.Float)
    rating_average = db.Column(db.Float, default=0.0)