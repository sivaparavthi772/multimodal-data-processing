# main.py

import os
import json
from app.data_extractor.text_processor import extract_text
from app.data_extractor.image_processor import extract_image_text
from app.data_extractor.audio_video_processor import extract_audio_text
from app.query_handler.llm_handler import get_gemini_answer

INPUT_DIR = "input_files"
OUTPUT_FILE = "output/extracted_data.json"

def process_files():
    data = {}
    for fname in os.listdir(INPUT_DIR):
        fpath = os.path.join(INPUT_DIR, fname)
        if fname.lower().endswith((".txt", ".pdf", ".docx", ".pptx", ".md")):
            data[fname] = extract_text(fpath)
        elif fname.lower().endswith((".png", ".jpg", ".jpeg")):
            data[fname] = extract_image_text(fpath)
        elif fname.lower().endswith((".mp3", ".mp4")):
            data[fname] = extract_audio_text(fpath)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    print("[✓] Extraction complete.")

from app.query_handler.llm_handler import list_available_models

list_available_models()

def query_knowledge_base():
    with open(OUTPUT_FILE, 'r', encoding='utf-8') as f:
        kb = json.load(f)
    query = input("Ask a question: ")
    prompt = "Context:\n" + "\n".join(kb.values()) + f"\n\nQuestion: {query}"
    answer = get_gemini_answer(prompt)
    print("\nAnswer:", answer)

if __name__ == "__main__":
    process_files()
    query_knowledge_base()
