from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
import sys
import os

# Add the app directory to the path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from database.connection import connect_to_mongo, close_mongo_connection
from services.crm_service import CRMService

app = FastAPI(title="AI Voice Booking Agent")

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()

@app.get("/")
async def health_check():
    return {"status": "healthy", "service": "AI Voice Booking"}

@app.get("/arenas")
async def get_arenas(game_type: str = None):
    crm = CRMService()
    arenas = await crm.get_available_arenas(game_type)
    return {"arenas": arenas, "count": len(arenas)}

@app.get("/players/{phone}")
async def get_player(phone: str):
    crm = CRMService()
    player = await crm.get_player_by_phone(phone)
    if player:
        return {"player": player}
    raise HTTPException(status_code=404, detail="Player not found")

@app.get("/bookings")
async def get_all_bookings():
    crm = CRMService()
    bookings = await crm.get_all_bookings()
    return {"bookings": bookings, "count": len(bookings)}

# 🎯 NEW VOICE UPLOAD ENDPOINTS
@app.post("/voice-booking")
async def handle_voice_booking(audio_file: UploadFile = File(...)):
    """
    Handle voice booking requests
    Upload an audio file and get booking processed
    """
    # Validate file type
    if not audio_file.content_type.startswith('audio/'):
        raise HTTPException(status_code=400, detail="File must be an audio file")
    
    # Check file size (limit to 10MB)
    if audio_file.size > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File too large. Maximum size is 10MB")
    
    try:
        # For now, we'll just return file info
        # In Week 2, we'll add actual voice processing
        file_info = {
            "filename": audio_file.filename,
            "content_type": audio_file.content_type,
            "size": audio_file.size,
            "status": "received"
        }
        
        return JSONResponse(
            status_code=200,
            content={
                "message": "Voice file received successfully",
                "file_info": file_info,
                "next_step": "Voice processing will be implemented in Week 2",
                "expected_response": "In the future, this will return booking confirmation or questions"
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing audio file: {str(e)}")

@app.post("/voice-test")
async def test_voice_endpoint():
    """
    Test endpoint to simulate voice booking without actual audio
    """
    return {
        "message": "Voice booking system ready",
        "simulation": {
            "input": "I want to book Counter-Strike for tomorrow at 3 PM",
            "processing": "Voice → Text → Intent → Booking",
            "output": "Booking confirmed for Counter-Strike tomorrow at 3:00 PM. Reference: ESB-ABC123"
        },
        "status": "Week 1 Complete - Ready for voice processing integration"
    }

@app.post("/test-booking")
async def test_booking():
    """Test endpoint to create a sample booking"""
    crm = CRMService()
    
    booking_data = {
        "player_id": "test_player_123",
        "arena_id": "test_arena_456",
        "game_type": "counter-strike",
        "booking_date": "2024-01-16T15:00:00",
        "duration_hours": 2,
        "total_cost": 5000.0,
        "status": "confirmed",
        "notes": "Test booking via API"
    }
    
    booking_id = await crm.create_booking(booking_data)
    return {"message": "Booking created successfully", "booking_id": booking_id}