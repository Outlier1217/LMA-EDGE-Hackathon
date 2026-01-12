import pdfplumber
import docx
from pptx import Presentation
import tempfile

def extract_text(file):
    filename = file.filename.lower()

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        file.save(tmp.name)
        path = tmp.name

    if filename.endswith(".pdf"):
        text = ""
        with pdfplumber.open(path) as pdf:
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    text += f"\n\n--- PAGE {i+1} ---\n\n"
                    text += page_text
        return text

    if filename.endswith(".docx"):
        doc = docx.Document(path)
        return "\n".join(p.text for p in doc.paragraphs)

    if filename.endswith(".pptx"):
        prs = Presentation(path)
        slides = []
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    slides.append(shape.text)
        return "\n".join(slides)

    return ""


# 🔑 NEW: chunk large legal documents safely
def chunk_text(text, chunk_size=4000):
    return [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
