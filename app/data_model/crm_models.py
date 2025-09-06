from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from bson import ObjectId

# Simple ObjectId handling
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")

class Player(BaseModel):
    name: str
    email: str
    phone: str
    game_preferences: List[str] = []
    skill_level: str = "beginner"
    created_at: Optional[datetime] = None

class Arena(BaseModel):
    name: str
    location: str
    games_supported: List[str] = []
    capacity: int
    hourly_rate: float
    availability_hours: dict = {}
    amenities: List[str] = []

class Booking(BaseModel):
    player_id: str
    arena_id: str
    game_type: str
    booking_date: str  # Simplified as string for now
    duration_hours: int
    total_cost: float
    status: str = "confirmed"
    booking_reference: Optional[str] = None
    created_at: Optional[datetime] = None
    notes: Optional[str] = None