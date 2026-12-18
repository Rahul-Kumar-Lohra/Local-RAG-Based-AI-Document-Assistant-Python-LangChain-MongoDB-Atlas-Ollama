# pyrefly: ignore [missing-import]
from pymongo import MongoClient

from config import (
    MONGO_URI,
    DATABASE_NAME,
    COLLECTION_NAME
)


# -------------------------------------------------
# MongoDB Connection
# -------------------------------------------------

client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]

collection = db[COLLECTION_NAME]


# -------------------------------------------------
# Test MongoDB Connection
# -------------------------------------------------

def test_connection():

    try:
        client.admin.command("ping")

        print("MongoDB connection successful.")

        return True

    except Exception as e:

        print("MongoDB connection failed:")
        print(e)

        return False


# -------------------------------------------------
# Insert Documents
# -------------------------------------------------

def insert_documents(documents):

    if not documents:
        print("No documents to insert.")
        return 0

    result = collection.insert_many(documents)

    print(
        f"{len(result.inserted_ids)} documents inserted successfully."
    )

    return len(result.inserted_ids)


# -------------------------------------------------
# Delete All Documents
# -------------------------------------------------

# def delete_all_documents():

#     result = collection.delete_many({})

#     print(
#         f"{result.deleted_count} documents deleted."
#     )

#     return result.deleted_count

def delete_all_documents():

    result = collection.delete_many({})

    print(
        f"{result.deleted_count} documents deleted."
    )

    return result.deleted_count


# -------------------------------------------------
# Vector Search
# -------------------------------------------------

def vector_search(
    query_vector,
    limit=3,
    num_candidates=100
):

    pipeline = [

        {
            "$vectorSearch": {

                "index": "vector_index",

                "path": "embedding",

                "queryVector": query_vector,

                "numCandidates": num_candidates,

                "limit": limit
            }
        },

        {
            "$project": {

                "_id": 0,

                "text": 1,

                "metadata": 1,

                "source": 1,

                "page": 1,

                "score": {
                    "$meta": "vectorSearchScore"
                }
            }
        }
    ]

    results = collection.aggregate(pipeline)

    return list(results)