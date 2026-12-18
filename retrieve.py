# pyrefly: ignore [missing-import]
from pymongo import MongoClient
# pyrefly: ignore [missing-import]
from langchain_ollama import OllamaEmbeddings

from config import (
    MONGO_URI,
    DATABASE_NAME,
    COLLECTION_NAME
)

# connect to MongoDB
client = MongoClient(MONGO_URI) 
db = client[DATABASE_NAME]
collection = db[COLLECTION_NAME]

# Load embedding model
embeddings = OllamaEmbeddings(model="nomic-embed-text")
print("Embedding model loaded ")

# Generate embedding for the query
question = "How much privilege leaves are allowed?"

# converting question into vector
query_vector = embeddings.embed_query(question)
print(len(query_vector))

results = collection.aggregate([
    {
        "$vectorSearch": {
            "index": "vector_index",
            "path": "embedding",
            "queryVector": query_vector,
            "numCandidates": 20,  
            "limit": 2
        }
    },
    {
        "$project": {
            "_id": 0,
            "text": 1,
            "page": 1,
            "similarity_score": {
                "$meta": "vectorSearchScore"
            }
        }
    }
])  

# convert results into list
results = list(results)
print("Retrieved:", len(results))

print("\nRetrieved Chunks")
print("="*60)

for doc in results:

    print()
    print("Similarity Score:", doc["similarity_score"])
    print()
    print(doc["text"])
    print("="*60)

# # Close connection
# client.close()

# print() 