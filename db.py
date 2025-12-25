from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["a_social_manager"]

posts_collection = db["posts"]
schedule_collection = db["weekly_schedule"]
facebook_collection = db["facebook_connections"]
