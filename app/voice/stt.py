import whisper
import tempfile
import os
from fastapi import UploadFile
import aiofiles

class SpeechToText:
    def __init__(self, model_size="base"):
        """
        Initialize Whisper model
        model_size options: tiny, base, small, medium, large
        """
        print(f"Loading Whisper {model_size} model...")
        self.model = whisper.load_model(model_size)
        print("Whisper model loaded successfully!")
    
    async def transcribe_upload(self, audio_file: UploadFile) -> str:
        """
        Transcribe audio from FastAPI upload
        """
        # Create temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            # Read and write file content
            content = await audio_file.read()
            tmp_file.write(content)
            tmp_file_path = tmp_file.name
        
        try:
            # Transcribe the temporary file
            result = self.model.transcribe(tmp_file_path)
            return result["text"].strip()
        finally:
            # Clean up temporary file
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
    
    def transcribe_file(self, audio_file_path: str) -> str:
        """
        Transcribe audio from file path
        """
        result = self.model.transcribe(audio_file_path)
        return result["text"].strip()
    
    def transcribe_with_details(self, audio_file_path: str) -> dict:
        """
        Get detailed transcription with timestamps
        """
        result = self.model.transcribe(audio_file_path)
        return {
            "text": result["text"].strip(),
            "language": result["language"],
            "segments": result["segments"]
        }