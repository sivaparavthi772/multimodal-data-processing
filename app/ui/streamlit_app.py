# app/ui/streamlit_app.py

import streamlit as st
from app.query_handler.llm_handler import get_gemini_answer
import json

st.title("Multimodal Knowledge Base")

uploaded_query = st.text_input("Enter your question:")

if st.button("Get Answer"):
    with open("output/extracted_data.json", "r") as f:
        context = json.load(f)
    prompt = "Context:\n" + "\n".join(context.values()) + f"\n\nQuestion: {uploaded_query}"
    result = get_gemini_answer(prompt)
    st.write("### Answer:")
    st.write(result)
