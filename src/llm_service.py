import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def generate_answer(context_docs, question):

    context = "\n".join(
        [doc.page_content for doc in context_docs]
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.3
    )

    prompt = f"""
    Answer only from the provided context.

    Context:
    {context}

    Question:
    {question}

    If answer is not present say:
    Answer not found in uploaded documents.
    """

    response = llm.invoke(prompt)

    return response.content