from flask import Flask
from content_api import content_bp
from planner_api import planner_bp
from preview_api import preview_bp
from facebook_api import facebook_bp

app = Flask(__name__)

app.register_blueprint(content_bp)
app.register_blueprint(planner_bp)
app.register_blueprint(preview_bp)
app.register_blueprint(facebook_bp)

@app.route("/", methods=["GET"])
def home():
    return {
        "status": "AI Social Media Manager API Running",
        "message": "Server is up"
    }


if __name__ == "__main__":
    print("=== REGISTERED ROUTES ===")
for rule in app.url_map.iter_rules():
    print(rule)
print("=========================")

app.run(host="127.0.0.1", port=5000, debug=False)







