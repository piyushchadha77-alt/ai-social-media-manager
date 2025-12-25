from flask import Blueprint, request, jsonify
from services import plan_week
from db import posts_collection, schedule_collection
import copy

planner_bp = Blueprint("planner", __name__)

@planner_bp.route("/weekly-plan", methods=["POST"])
def weekly_plan():
    data = request.json or {}

    # 1️⃣ Fetch posts WITHOUT _id
    posts = list(posts_collection.find({}, {"_id": 0}))

    # 2️⃣ Create schedule (pure Python dict)
    schedule = plan_week(posts, data.get("preferred_days"))

    # 3️⃣ Save a COPY to MongoDB (Mongo adds _id here)
    schedule_collection.delete_many({})
    schedule_collection.insert_one(copy.deepcopy(schedule))

    # 4️⃣ Return ORIGINAL schedule (no ObjectId inside)
    return jsonify({
        "success": True,
        "schedule": schedule
    })

