# app/query_handler/llm_handler.py

import google.generativeai as genai
import os

# Configure API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def list_available_models():
    print("Available models:")
    for m in genai.list_models():
        print(f"- {m.name} | supports: {m.supported_generation_methods}")

def get_gemini_answer(prompt_text):
    try:
        # Use the correct working model name
        model = genai.GenerativeModel("models/gemini-pro-latest")
        response = model.generate_content(prompt_text)
        return response.text
    except Exception as e:
        return f"LLM Error: {e}"
