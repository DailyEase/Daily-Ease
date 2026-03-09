from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from ..extensions import db
from ..models.review import Review
from ..models.order import Order
from ..models.seller_profile import SellerProfile

review_bp = Blueprint("reviews", __name__)

@review_bp.route("/", methods=["POST"])
@jwt_required()
def create_review():
    data = request.get_json()

    review = Review(
        order_id=data["order_id"],
        rating=data["rating"],
        comment=data["comment"]
    )

    db.session.add(review)
    db.session.commit()

    # Update seller rating
    order = Order.query.get(data["order_id"])
    seller_profile = SellerProfile.query.filter_by(user_id=order.seller_id).first()

    reviews = Review.query.join(Order).filter(Order.seller_id == order.seller_id).all()
    avg = sum(r.rating for r in reviews) / len(reviews)
    seller_profile.rating_average = avg
    db.session.commit()

    return jsonify({"message": "Review added"})