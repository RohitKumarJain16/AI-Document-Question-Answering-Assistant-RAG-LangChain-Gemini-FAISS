# AI Document Question Answering Assistant

An AI-powered document question answering app built with Streamlit, LangChain, Google Gemini, and FAISS.

Upload one or more PDF files, build a vector store from their contents, and ask natural-language questions about the uploaded documents. The app retrieves relevant chunks from the indexed PDFs and sends them to Gemini to generate an answer grounded in the provided context.

## Features

- Upload multiple PDF documents
- Extract text from PDFs with `pypdf`
- Split text into chunks for retrieval
- Create a local FAISS vector store
- Retrieve relevant context for each question
- Generate answers with Google Gemini
- Show a simple Streamlit interface for document Q&A

## Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini
- FAISS
- `python-dotenv`
- `pypdf`

## Project Structure

```text
AI-Document-Question-Answering-Assistant/
├── app.py
├── requirements.txt
├── README.md
├── .env
├── faiss_index/
│   ├── index.faiss
│   ├── index.pkl
│   └── .gitkeep
└── src/
    ├── __init__.py
    ├── llm_service.py
    ├── pdf_handler.py
    └── vector_store.py
```

## How It Works

1. The user uploads one or more PDF files in the Streamlit sidebar.
2. `pdf_handler.py` extracts text from every page in those PDFs.
3. `vector_store.py` splits the text into chunks and embeds them with `GoogleGenerativeAIEmbeddings`.
4. The chunks are saved into a local FAISS index inside `faiss_index/`.
5. When the user asks a question, the app searches for the most relevant chunks.
6. `llm_service.py` sends the retrieved context plus the question to Gemini and returns the answer.

## Prerequisites

- Python 3.10 or newer
- A Google API key with access to Gemini models and embeddings

## Setup

1. Create and activate a virtual environment.

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install the dependencies.

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root and add your Google API key.

   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Run the App

Start Streamlit from the project root:

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal, usually:

- `http://localhost:8501`

## Usage

1. Upload one or more PDF files in the sidebar.
2. Click **Build Vector Store**.
3. Enter a question in the text box.
4. Read the answer generated from the uploaded documents.

If the answer is not present in the documents, the app is instructed to reply:

- `Answer not found in uploaded documents.`

## Configuration Notes

- The app checks whether `GOOGLE_API_KEY` is loaded and shows the status in the sidebar.
- The vector store is saved locally in `faiss_index/`.
- `faiss_index/index.faiss` and `faiss_index/index.pkl` are generated artifacts and can be recreated by rebuilding the vector store.
- The retrieval step currently returns the top 4 most similar chunks.

## File Overview

### `app.py`

Main Streamlit entry point. Handles file upload, vector store creation, question input, and response rendering.

### `src/pdf_handler.py`

Reads uploaded PDFs and extracts raw text page by page.

### `src/vector_store.py`

Chunks extracted text, creates the FAISS index, and retrieves relevant context for a query.

### `src/llm_service.py`

Builds the Gemini prompt and generates the final answer from retrieved document context.

## Troubleshooting

- If the sidebar shows `Google API Key Missing`, verify that `.env` is present and contains `GOOGLE_API_KEY`.
- If the app cannot build the vector store, make sure you uploaded at least one PDF.
- If answers seem off, the source PDFs may be scanned images or contain low-quality text extraction.
- If you change the document set, rebuild the vector store so the index matches the current uploads.

## Security Note

The app uses `allow_dangerous_deserialization=True` when loading the local FAISS index. That is common for local development, but you should only load trusted indexes.

## License

No license file is currently included.
