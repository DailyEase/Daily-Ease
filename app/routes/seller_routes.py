from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.user import User
from ..models.seller_profile import SellerProfile

# Blueprint with URL prefix
seller_bp = Blueprint("sellers", __name__, url_prefix="/sellers")


@seller_bp.route("/profile", methods=["POST"])
@jwt_required()
def create_profile():
    # convert jwt identity back to integer
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)

    if user.role != "seller":
        return jsonify({"message": "Only sellers can create profile"}), 403

    data = request.get_json()

    profile = SellerProfile(
        user_id=user.id,
        service_type=data["service_type"],
        description=data["description"],
        hourly_rate=data["hourly_rate"]
    )

    db.session.add(profile)
    db.session.commit()

    return jsonify({"message": "Profile created successfully"})


@seller_bp.route("/feed", methods=["GET"])
@jwt_required()
def feed():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)

    sellers = SellerProfile.query.join(User).filter(
        User.city == user.city,
        User.area == user.area
    ).all()

    result = []

    for s in sellers:
        result.append({
            "service_type": s.service_type,
            "description": s.description,
            "hourly_rate": s.hourly_rate,
            "rating": s.rating_average
        })

    return jsonify(result)


@seller_bp.route("/filter", methods=["GET"])
@jwt_required()
def filter_sellers():
    service_type = request.args.get("service_type")

    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)

    sellers = SellerProfile.query.join(User).filter(
        User.city == user.city,
        User.area == user.area,
        SellerProfile.service_type == service_type
    ).all()

    return jsonify([
        {
            "service_type": s.service_type,
            "hourly_rate": s.hourly_rate,
            "rating": s.rating_average
        }
        for s in sellers
    ])