import os
import sys
import streamlit as st
from dotenv import load_dotenv

# Ensure the root package directory path is cleanly appended before loading modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment configs safely
load_dotenv()
if os.getenv("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# Safe imports from our package modules
from src.pdf_handler import extract_text_from_pdfs
from src.vector_store import build_vector_store, get_relevant_context
from src.llm_service import generate_answer

st.set_page_config(page_title="AI Document QA System", page_icon="🕵️‍♂️", layout="centered")
st.title("🕵️‍♂️ Modular AI Document QA Assistant")
st.write("An enterprise-ready architectural template exploring RAG pipelines built with LangChain & Gemini.")

# --- SIDEBAR: Document Ingestion ---
with st.sidebar:
    st.header("📂 Ingestion Layer")
    uploaded_files = st.file_uploader("Upload reference PDFs:", type=["pdf"], accept_multiple_files=True)
    
    if st.button("Build Knowledge Vector Store"):
        if uploaded_files:
            with st.spinner("Extracting & Vectorizing Document Context..."):
                raw_text = extract_text_from_pdfs(uploaded_files)
                is_success = build_vector_store(raw_text)
                if is_success:
                    st.success("Vector database successfully compiled!")
                else:
                    st.error("Processing failed. Could not parse valuable text strings.")
        else:
            st.warning("Please submit documents prior to executing builds.")

# --- MAIN PAGE: Query UI ---
query_input = st.text_input("💬 Query your data library:")
if query_input:
    with st.spinner("Executing Semantic Search & LLM Inference..."):
        matched_context = get_relevant_context(query_input)
        answer = generate_answer(matched_context, query_input)
        
        st.write("### 🤖 Response:")
        st.info(answer)