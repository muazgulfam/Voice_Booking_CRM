from datetime import datetime
from typing import List, Optional
import uuid
import sys
import os

# Add the app directory to the path
current_dir = os.path.dirname(os.path.abspath(__file__))
app_dir = os.path.dirname(current_dir)
sys.path.insert(0, app_dir)

from database.connection import get_database

class CRMService:
    def __init__(self):
        self.db = get_database()

    async def get_available_arenas(self, game_type: str = None) -> List[dict]:
        query = {}
        if game_type:
            query = {"games_supported": {"$in": [game_type]}}
        
        arenas = await self.db.arenas.find(query).to_list(100)
        
        # Convert ObjectId to string
        for arena in arenas:
            arena["_id"] = str(arena["_id"])
        
        return arenas

    async def get_player_by_phone(self, phone: str) -> Optional[dict]:
        player = await self.db.players.find_one({"phone": phone})
        if player:
            player["_id"] = str(player["_id"])
        return player

    async def create_player(self, player_data: dict) -> str:
        if "created_at" not in player_data:
            player_data["created_at"] = datetime.utcnow()
        
        result = await self.db.players.insert_one(player_data)
        return str(result.inserted_id)

    async def create_booking(self, booking_data: dict) -> str:
        # Generate booking reference if not provided
        if "booking_reference" not in booking_data:
            booking_data["booking_reference"] = f"ESB-{uuid.uuid4().hex[:8].upper()}"
        
        if "created_at" not in booking_data:
            booking_data["created_at"] = datetime.utcnow()
        
        result = await self.db.bookings.insert_one(booking_data)
        return str(result.inserted_id)

    async def get_booking_by_reference(self, reference: str) -> Optional[dict]:
        booking = await self.db.bookings.find_one({"booking_reference": reference})
        if booking:
            booking["_id"] = str(booking["_id"])
        return booking

    async def get_all_bookings(self) -> List[dict]:
        bookings = await self.db.bookings.find({}).to_list(100)
        for booking in bookings:
            booking["_id"] = str(booking["_id"])
        return bookings