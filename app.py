from pymongo import MongoClient
# pyrefly: ignore [missing-import]
from langchain_ollama import ChatOllama, OllamaEmbeddings
# pyrefly: ignore [missing-import]
import streamlit as st

from config import (
    MONGO_URI,
    DATABASE_NAME,
    COLLECTION_NAME,
    LLM_MODEL,
    EMBEDDING_MODEL,
)

# -----------------------------
# MongoDB
# -----------------------------
client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]
collection = db[COLLECTION_NAME]

# -----------------------------
# Models
# -----------------------------
llm = ChatOllama(model=LLM_MODEL)

embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)

# -----------------------------
# Page
# -----------------------------
st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📄",
    layout="wide",
)

st.title("📄 PDF RAG Chatbot")

st.write("Ask questions about your PDF.")

query = st.text_input("Ask a question")

if st.button("Ask"):

    if query.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

    # -----------------------------
    # Generate query embedding
    # -----------------------------
    query_vector = embeddings.embed_query(query)

    # -----------------------------
    # Vector Search
    # -----------------------------
    pipeline = [
        {
            "$vectorSearch": {
                "index": "vector_index",
                "path": "embedding",
                "queryVector": query_vector,
                "numCandidates": 100,
                "limit": 3,
            }
        }
    ]

    results = collection.aggregate(pipeline)

    context = ""

    sources = []

    for doc in results:

        context += doc["text"] + "\n\n"

        if "metadata" in doc and "page" in doc["metadata"]:
            page = doc["metadata"]["page"] + 1
            sources.append(f"Page {page}")
        else:
            sources.append("Unknown Page")

    prompt = f"""
You are an HR policy assistant.

Answer ONLY using the context below.

If the answer is not present, say:

"I don't know based on the document."

Context:

{context}

Question:

{query}
"""

    with st.spinner("Searching document and generating answer..."):
        response = llm.invoke(prompt)

    st.subheader("Answer")

    st.write(response.content)

    st.subheader("Source Pages")

    st.write(", ".join(sources))