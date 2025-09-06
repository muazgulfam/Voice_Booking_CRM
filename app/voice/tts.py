import os
import tempfile
from TTS.api import TTS
from typing import Optional

class TextToSpeech:
    def __init__(self, model_name: str = "tts_models/en/ljspeech/tacotron2-DDC"):
        """
        Initialize TTS model
        """
        print(f"Loading TTS model: {model_name}")
        self.tts = TTS(model_name)
        print("TTS model loaded successfully!")
    
    def synthesize_to_file(self, text: str, output_path: str) -> str:
        """
        Convert text to speech and save to file
        """
        self.tts.tts_to_file(text=text, file_path=output_path)
        return output_path
    
    def synthesize_to_temp_file(self, text: str) -> str:
        """
        Convert text to speech and save to temporary file
        Returns the temporary file path
        """
        # Create temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_path = temp_file.name
        temp_file.close()
        
        # Generate speech
        self.tts.tts_to_file(text=text, file_path=temp_path)
        return temp_path
    
    def synthesize_response(self, text: str, response_id: str) -> str:
        """
        Generate speech for a response with specific ID
        Useful for caching responses
        """
        output_dir = "generated_audio"
        os.makedirs(output_dir, exist_ok=True)
        
        output_path = os.path.join(output_dir, f"response_{response_id}.wav")
        return self.synthesize_to_file(text, output_path)