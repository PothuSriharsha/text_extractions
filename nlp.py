import streamlit as st
from PyPDF2 import PdfReader
from docx import Document

# --- Page Setup ---
st.set_page_config(page_title="Document Text Extractor", page_icon="📄", layout="centered")

st.title("📄 Document Text Extractor")
st.write("Upload a document file below to extract and view its text content.")

# --- File Upload ---
uploaded_file = st.file_uploader(
    "📂 Choose a document",
    type=["pdf", "docx", "txt"],
    help="Supported formats: PDF, DOCX, and TXT"
)

# --- Extraction Functions ---
def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text.strip() or "⚠️ No extractable text found in this PDF."

def extract_text_from_docx(file):
    doc = Document(file)
    text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
    return text.strip() or "⚠️ No text found in this DOCX file."

def extract_text_from_txt(file):
    try:
        return file.read().decode("utf-8").strip() or "⚠️ The TXT file is empty."
    except:
        return "⚠️ Could not decode the TXT file."

# --- Logic ---
if uploaded_file is not None:
    st.success(f"✅ File uploaded successfully: {uploaded_file.name}")

    # Extract text
    extracted_text = ""
    if uploaded_file.name.endswith(".pdf"):
        extracted_text = extract_text_from_pdf(uploaded_file)
    elif uploaded_file.name.endswith(".docx"):
        extracted_text = extract_text_from_docx(uploaded_file)
    elif uploaded_file.name.endswith(".txt"):
        extracted_text = extract_text_from_txt(uploaded_file)
    else:
        extracted_text = "❌ Unsupported file type."

    # --- Output ---
    st.subheader("📜 Extracted Text")
    st.text_area("Text Content:", extracted_text, height=400)
    
    # Show text statistics
    if extracted_text and not extracted_text.startswith("⚠️"):
        st.info(f"📊 Text Statistics: {len(extracted_text)} characters, {len(extracted_text.split())} words")

else:
    st.info("👆 Please upload a document to begin text extraction.")