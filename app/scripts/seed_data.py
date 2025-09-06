import asyncio
import sys
import os

# Add the parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime
from app.database.connection import connect_to_mongo, get_database

async def seed_database():
    print("Connecting to database...")
    await connect_to_mongo()
    db = get_database()
    
    # Clear existing data
    print("Clearing existing data...")
    await db.arenas.delete_many({})
    await db.players.delete_many({})
    await db.bookings.delete_many({})
    
    # Seed Arenas
    arenas = [
        {
            "name": "GameZone Arena",
            "location": "Downtown Mall, Karachi",
            "games_supported": ["counter-strike", "valorant", "fifa"],
            "capacity": 20,
            "hourly_rate": 2500.0,  # PKR
            "availability_hours": {
                "monday": ["09:00-22:00"],
                "tuesday": ["09:00-22:00"],
                "wednesday": ["09:00-22:00"],
                "thursday": ["09:00-22:00"],
                "friday": ["09:00-24:00"],
                "saturday": ["10:00-24:00"],
                "sunday": ["10:00-20:00"]
            },
            "amenities": ["High-end PCs", "Gaming Chairs", "Snacks", "Drinks"]
        },
        {
            "name": "Pro Esports Center",
            "location": "Gulshan-e-Iqbal, Karachi",
            "games_supported": ["league of legends", "dota 2", "fortnite"],
            "capacity": 30,
            "hourly_rate": 3000.0,  # PKR
            "availability_hours": {
                "monday": ["10:00-22:00"],
                "tuesday": ["10:00-22:00"],
                "wednesday": ["10:00-22:00"],
                "thursday": ["10:00-22:00"],
                "friday": ["10:00-24:00"],
                "saturday": ["12:00-24:00"],
                "sunday": ["12:00-20:00"]
            },
            "amenities": ["Professional Setup", "Streaming Equipment", "Tournament Room"]
        }
    ]
    
    result = await db.arenas.insert_many(arenas)
    print(f"✅ Seeded {len(result.inserted_ids)} arenas!")
    
    # Seed some sample players
    players = [
        {
            "name": "Ahmed Khan",
            "email": "ahmed@example.com",
            "phone": "03001234567",
            "game_preferences": ["counter-strike", "valorant"],
            "skill_level": "intermediate",
            "created_at": datetime.utcnow()
        },
        {
            "name": "Sara Ali",
            "email": "sara@example.com", 
            "phone": "03009876543",
            "game_preferences": ["fifa", "fortnite"],
            "skill_level": "beginner",
            "created_at": datetime.utcnow()
        }
    ]
    
    result = await db.players.insert_many(players)
    print(f"✅ Seeded {len(result.inserted_ids)} players!")
    
    print("🎉 Database seeding completed successfully!")

if __name__ == "__main__":
    asyncio.run(seed_database())