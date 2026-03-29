from pymongo import MongoClient
import os

def get_database():
    """Connect to MongoDB and return database instance"""
    mongo_uri = os.getenv("MONGO_URI")
    if not mongo_uri:
        raise ValueError("MONGO_URI not set")
    
    client = MongoClient(mongo_uri)
    db = client["threat_intel"]
    return db

db = get_database()
iocs_collection = db["iocs"]