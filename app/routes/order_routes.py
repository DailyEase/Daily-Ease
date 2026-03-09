from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.order import Order

order_bp = Blueprint("orders", __name__)

@order_bp.route("/bulk", methods=["POST"])
@jwt_required()
def create_order():
    data = request.get_json()

    order = Order(
        consumer_id=get_jwt_identity(),
        seller_id=data["seller_id"],
        quantity=data.get("quantity"),
        duration=data.get("duration"),
        total_price=data["total_price"]
    )

    db.session.add(order)
    db.session.commit()

    return jsonify({"message": "Order created"})