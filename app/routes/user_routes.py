from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.user import User

user_bp = Blueprint("user", __name__)

@user_bp.route("/profile", methods=["GET"])
@jwt_required()
def get_profile():
    user = User.query.get(get_jwt_identity())

    return jsonify({
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "city": user.city,
        "area": user.area
    })


@user_bp.route("/role", methods=["POST"])
@jwt_required()
def update_role():
    user = User.query.get(get_jwt_identity())
    data = request.get_json()

    if data["role"] not in ["consumer", "seller"]:
        return jsonify({"message": "Invalid role"}), 400

    user.role = data["role"]
    db.session.commit()

    return jsonify({"message": "Role updated"})