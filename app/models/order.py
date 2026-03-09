from ..extensions import db

class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    consumer_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    seller_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    status = db.Column(
        db.Enum("Pending","Accepted","Rejected","Completed", name="order_status"),
        default="Pending"
    )

    quantity = db.Column(db.Integer)
    duration = db.Column(db.Integer)
    total_price = db.Column(db.Float)