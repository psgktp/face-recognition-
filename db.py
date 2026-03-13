from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["face_auth_db"]
users = db["users"]

# 🔹 FORCE database + collection creation on first run
def initialize_db():
    if "users" not in db.list_collection_names():
        users.insert_one({
            "_init": True,
            "created_at": datetime.utcnow()
        })
        users.delete_one({"_init": True})
        print("Database initialized")

# Run initialization automatically
initialize_db()
