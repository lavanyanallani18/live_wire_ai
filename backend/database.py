from pymongo import MongoClient

# Initialize MongoDB connection (update URI if needed)
mongo_client = MongoClient("mongodb://localhost:27017")

db = mongo_client["AI_Popups"]
chat_collection = db["ChatHistory"]

def store_message(client_id, message):
    chat_collection.insert_one({"client_id": client_id, "message": message})

def fetch_messages(client_id):
    return list(chat_collection.find({"client_id": client_id}, {"_id": 0}))
