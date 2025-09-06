from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from ..database.connection import connect_to_mongo, close_mongo_connection
from ..services.crm_service import CRMService

app = FastAPI(title="AI Voice Booking CRM")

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
async def get_arenas():
    crm = CRMService()
    arenas = await crm.db.arenas.find({}).to_list(100)
    # Convert ObjectId to string for JSON serialization
    for arena in arenas:
        arena["_id"] = str(arena["_id"])
    return {"arenas": arenas}

@app.get("/players/{phone}")
async def get_player(phone: str):
    crm = CRMService()
    player = await crm.get_player_by_phone(phone)
    if player:
        player["_id"] = str(player["_id"])
        return {"player": player}
    raise HTTPException(status_code=404, detail="Player not found")

@app.post("/voice-booking")
async def handle_voice_booking(audio_file: UploadFile = File(...)):
    # This will process the audio file and create booking
    return {"message": "Audio received", "filename": audio_file.filename}