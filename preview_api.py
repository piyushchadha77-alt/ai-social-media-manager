from flask import Blueprint, request, jsonify
from db import posts_collection

preview_bp = Blueprint("preview", __name__)

@preview_bp.route("/posts", methods=["GET"])
def get_posts():
    posts = list(posts_collection.find({}, {"_id": 0}))
    return jsonify({
        "success": True,
        "posts": posts
    })

@preview_bp.route("/posts/<int:index>", methods=["PUT"])
def update_post(index):
    posts = list(posts_collection.find({}, {"_id": 0}))
    posts[index]["caption"] = request.json["caption"]
    posts_collection.delete_many({})
    posts_collection.insert_many(posts)
    return jsonify({"success": True})

@preview_bp.route("/posts/<int:index>", methods=["DELETE"])
def delete_post(index):
    posts = list(posts_collection.find({}, {"_id": 0}))
    posts.pop(index)
    posts_collection.delete_many({})
    posts_collection.insert_many(posts)
    return jsonify({"success": True})
