# services.py

ALLOWED_BUSINESS_TYPES = ["cafe", "hotel", "homestay"]
ALLOWED_TONES = ["professional", "witty", "friendly"]
ALLOWED_POST_TYPES = ["promo", "tip", "update"]

TEMPLATES = {
    "hotel": {
        "promo": [
            "Book your stay at {name}.",
            "Luxury and comfort at {name}.",
            "Your perfect getaway starts at {name}."
        ],
        "tip": [
            "Hotel tip: Book early for best rooms.",
            "Check amenities before booking.",
            "Comfort matters while travelling."
        ],
        "update": [
            "{name} has upgraded guest services.",
            "New facilities added at {name}.",
            "{name} welcomes you again."
        ]
    },
    "cafe": {
        "promo": [
            "Enjoy fresh coffee at {name}.",
            "Your coffee break destination – {name}.",
            "Sip and relax at {name}."
        ],
        "tip": [
            "Cafe tip: Fresh beans taste better.",
            "Pair coffee with snacks.",
            "Consistency builds taste."
        ],
        "update": [
            "{name} serving fresh coffee daily.",
            "New menu items launched.",
            "Exciting updates coming soon."
        ]
    },
    "homestay": {
        "promo": [
            "Peaceful stay at {name}.",
            "Your home away from home.",
            "Experience local hospitality."
        ],
        "tip": [
            "Respect local culture.",
            "Talk to hosts for better experience.",
            "Slow travel is meaningful."
        ],
        "update": [
            "{name} now open for guests.",
            "Seasonal offers available.",
            "Bookings open now."
        ]
    }
}
def plan_week(posts, preferred_days=None):
    days = preferred_days or ["Monday", "Wednesday", "Friday"]
    schedule = {}

    for i, post in enumerate(posts):
        schedule[days[i % len(days)]] = post

    return schedule
def generate_posts(data):
    bt = data["business_description"]
    tone = data["tone"]
    pt = data["post_type"]
    freq = data["frequency"]
    name = data["business_name"]

    if bt not in ALLOWED_BUSINESS_TYPES:
        raise ValueError("Invalid business description")
    if tone not in ALLOWED_TONES:
        raise ValueError("Invalid tone")
    if pt not in ALLOWED_POST_TYPES:
        raise ValueError("Invalid post type")

    posts = []
    for i in range(min(freq, 5)):
        posts.append({
            "business_name": name,
            "business_description": bt,
            "tone": tone,
            "post_type": pt,
            "caption": TEMPLATES[bt][pt][i % 3].format(name=name)
        })

    return posts
