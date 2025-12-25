from flask import Blueprint, jsonify
from db import facebook_collection

facebook_bp = Blueprint("facebook", __name__)

@facebook_bp.route("/facebook/connect", methods=["POST"])
def connect_facebook():
    facebook_collection.insert_one({
        "status": "connected",
        "mock_token": "FB_MOCK_123456"
    })

    return jsonify({
        "success": True,
        "message": "Facebook page connected successfully",
        "mock_token": "FB_MOCK_123456"
    })
