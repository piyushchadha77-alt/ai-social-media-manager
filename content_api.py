from flask import Blueprint, request, jsonify
from services import generate_posts
from db import posts_collection
import copy

content_bp = Blueprint("content", __name__)

@content_bp.route("/generate-content", methods=["POST"])
def generate_content():
    posts = generate_posts(request.json)

    posts_collection.delete_many({})
    posts_collection.insert_many(copy.deepcopy(posts))

    return jsonify({
        "success": True,
        "posts": posts
    })

