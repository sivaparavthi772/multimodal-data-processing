# app/data_extractor/text_processor.py

import os
import docx
import pptx
import fitz  # PyMuPDF
import markdown

def extract_text(file_path):
    ext = os.path.splitext(file_path)[-1].lower()
    try:
        if ext == ".txt":
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        elif ext == ".pdf":
            doc = fitz.open(file_path)
            return "\n".join(page.get_text() for page in doc)
        elif ext == ".docx":
            doc = docx.Document(file_path)
            return "\n".join(p.text for p in doc.paragraphs)
        elif ext == ".pptx":
            ppt = pptx.Presentation(file_path)
            return "\n".join(shape.text for slide in ppt.slides for shape in slide.shapes if hasattr(shape, "text"))
        elif ext == ".md":
            with open(file_path, 'r', encoding='utf-8') as f:
                return markdown.markdown(f.read())
    except Exception as e:
        return f"Error reading {file_path}: {e}"
    return ""
