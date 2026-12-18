# pyrefly: ignore [missing-import]
from pymongo import MongoClient

# pyrefly: ignore [missing-import]
from langchain_ollama import OllamaEmbeddings
# pyrefly: ignore [missing-import]
from langchain_ollama import ChatOllama

from config import (
    MONGO_URI,
    DATABASE_NAME,
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    LLM_MODEL
)

# Connect to MongoDB
client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]

collection = db[COLLECTION_NAME]

# Load the Embedding Model
embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)

# load LLM
llm = ChatOllama(model=LLM_MODEL)

# Generate Embedding for the Query
question = "How much privilege leave can I carry forward?"
question_embedding = embeddings.embed_query(question)

print("\nQuery Vector")
print("=" * 50)
print(question_embedding[:5])

# Perform MongoDB Vector Search
pipeline = [
    {
        "$vectorSearch": {
            "index": "vector_index",
            "path": "embedding",
            "queryVector": question_embedding,
            "numCandidates": 50,
            "limit": 5
        }
    }
]

# execute the search
results = list(collection.aggregate(pipeline))

print("\nRetrieved Chunks")
print("=" * 60)

for i, result in enumerate(results):
    print(f"\nChunk {i+1}")
    print(result["text"])


# build the context
context = ""

for result in results:
    context += result["text"] + "\n\n"

prompt = f"""
You are a helpful assistant.

Use ONLY the context below to answer the question.

Context:

{context}

Question:

{question}

Answer:
"""

response = llm.invoke(prompt)

print("\nAnswer")
print("=" * 60)

print(response.content)

client.close()