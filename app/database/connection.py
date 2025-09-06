from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional

class MongoDatabase:
    client: Optional[AsyncIOMotorClient] = None
    database = None

# MongoDB connection
async def connect_to_mongo():
    MongoDatabase.client = AsyncIOMotorClient("mongodb://localhost:27017")
    MongoDatabase.database = MongoDatabase.client.esports_booking_crm
    print("Connected to MongoDB!")

async def close_mongo_connection():
    if MongoDatabase.client:
        MongoDatabase.client.close()
        print("Disconnected from MongoDB!")

# Get database instance
def get_database():
    return MongoDatabase.database