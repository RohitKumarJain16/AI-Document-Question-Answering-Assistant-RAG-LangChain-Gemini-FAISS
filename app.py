import os
import streamlit as st

from dotenv import load_dotenv

from src.pdf_handler import extract_text_from_pdfs
from src.vector_store import (
    build_vector_store,
    get_relevant_context
)
from src.llm_service import generate_answer


load_dotenv()

st.write("API Key Found:", bool(os.getenv("GOOGLE_API_KEY")))

st.set_page_config(
    page_title="AI PDF Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI PDF Question Answering System")

api_loaded = bool(os.getenv("GOOGLE_API_KEY"))

with st.sidebar:

    st.header("Configuration")

    if api_loaded:
        st.success("Google API Key Loaded")
    else:
        st.error("Google API Key Missing")

    st.divider()

    uploaded_files = st.file_uploader(
        "Upload PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Build Vector Store"):

        if not uploaded_files:
            st.warning("Please upload PDFs first.")

        else:

            with st.spinner("Reading PDFs..."):

                raw_text = extract_text_from_pdfs(
                    uploaded_files
                )

                success = build_vector_store(
                    raw_text
                )

                if success:
                    st.success(
                        "Vector Store Created Successfully"
                    )
                else:
                    st.error(
                        "Failed to Create Vector Store"
                    )

st.divider()

question = st.text_input(
    "Ask a question from your uploaded PDFs"
)

if question:

    with st.spinner("Generating Answer..."):

        docs = get_relevant_context(question)

        answer = generate_answer(
            docs,
            question
        )

        st.subheader("Answer")

        st.write(answer)