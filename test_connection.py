# pyrefly: ignore [missing-import]
from pymongo import MongoClient
from config import MONGO_URI

try:
    client = MongoClient(MONGO_URI)
    client.admin.command("ping")
    print("Connection Successful")
except Exception as e:
    print("❌ Failed to connect to MongoDB", e)
    