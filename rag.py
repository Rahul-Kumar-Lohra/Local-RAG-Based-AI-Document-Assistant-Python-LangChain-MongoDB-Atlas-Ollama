from retrieve import query_vector
from pymongo import MongoClient

# pyrefly: ignore [missing-import]
from langchain_ollama import OllamaEmbeddings
# pyrefly: ignore [missing-import]
from langchain_ollama import ChatOllama

from config import (
    MONGO_URI,
    DATABASE_NAME,
    COLLECTION_NAME,
    LLM_MODEL
)

# connect to MongoDB
client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]

collection = db[COLLECTION_NAME]


# Load embeddings and LLM
embeddings = OllamaEmbeddings(model="nomic-embed-text")
llm = ChatOllama(model=LLM_MODEL)  

print("LLM and Embeddings loaded successfully") 

question = input("\nAsk a question:")

print("\nQuestion:", question)
print("=" * 60)

# create question embedding
query_vector = embeddings.embed_query(question)

print("Query Vector")
print("="*60)
print(query_vector)

print("\nQuery Vector Length:",len(query_vector))
print("\nQuery Vector Preview:",query_vector[:5])

# Perform MongoDB Vector Search
results = collection.aggregate([
    
    {
        "$vectorSearch":{
            "index":"vector_index",
            "path":"embedding",
            "queryVector":query_vector,
            "numCandidates":20,
            "limit":3
        }
    },
    {
        "$project":{
            "_id":0,
            "text":1,
            "page":1,
            "score":{
                "$meta":"vectorSearchScore"
            }
        }
    }
])

results = list(results)

# build the context
context = ""

print("\nRetrieved Chunks")
print("=" * 60)

for i, doc in enumerate(results):

    print(f"\nChunk {i+1}")
    print(f"Score: {doc['score']:.4f}")
    print("-" * 60)
    print(doc["text"])

    # context += doc["text"] + "\n\n"
    page = doc.get("page", "Unknown")
    context += f"[Page {page}] {doc['text']}\n\n"

print("\nSources:")
for doc in results:
    print(f"- Page {doc.get('page', 'Unknown')}")

# # create the prompt
prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the information provided in the context.

If the answer is not available in the context, say:

"I couldn't find that information in the document."

Context:

{context}

Question:

{question}

Answer:
"""
# ask Qwen
response = llm.invoke(prompt)

print("=" * 60)
print("Final Answer")
print("=" * 60)

print(response.content)