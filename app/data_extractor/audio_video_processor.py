# app/data_extractor/audio_video_processor.py

import whisper
import os

model = whisper.load_model("base")

def extract_audio_text(audio_path):
    try:
        result = model.transcribe(audio_path)
        return result["text"]
    except Exception as e:
        return f"Error processing audio/video: {e}"
