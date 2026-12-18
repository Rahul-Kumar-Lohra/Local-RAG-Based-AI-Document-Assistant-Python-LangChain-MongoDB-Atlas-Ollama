# pyrefly: ignore [missing-import]

# pyrefly: ignore [missing-import]
from langchain_community.document_loaders import PyPDFLoader
# pyrefly: ignore [missing-import]
from langchain_text_splitters import RecursiveCharacterTextSplitter
# pyrefly: ignore [missing-import]
from langchain_ollama import OllamaEmbeddings
# pyrefly: ignore [missing-import]
from pymongo import MongoClient

from config import (
    MONGO_URI,
    DATABASE_NAME,
    COLLECTION_NAME,
    EMBEDDING_MODEL
)


# -------------------------------------------------
# MongoDB Connection
# -------------------------------------------------

client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]

collection = db[COLLECTION_NAME]


# -------------------------------------------------
# Embedding Model
# -------------------------------------------------

embeddings = OllamaEmbeddings(
    model=EMBEDDING_MODEL
)


# -------------------------------------------------
# Ingest PDF
# -------------------------------------------------

def ingest_pdf(pdf_path, document_name=None):

    print("=" * 60)
    print("PDF INGESTION")
    print("=" * 60)

    print(f"\nProcessing PDF: {pdf_path}")

    # -------------------------------------------------
    # 1. Load PDF
    # -------------------------------------------------

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    print(
        f"Total Pages: {len(documents)}"
    )

    # -------------------------------------------------
    # 2. Split Documents
    # -------------------------------------------------

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(
        documents
    )

    print(
        f"Total Chunks: {len(chunks)}"
    )

    # -------------------------------------------------
    # 3. Generate Embeddings
    # -------------------------------------------------

    print("\nGenerating embeddings...")

    chunk_vectors = embeddings.embed_documents(
        [
            chunk.page_content
            for chunk in chunks
        ]
    )

    print(
        "Embeddings generated successfully."
    )

    print(
        f"Embedding dimension: "
        f"{len(chunk_vectors[0])}"
    )

    # -------------------------------------------------
    # 4. Prepare MongoDB Documents
    # -------------------------------------------------

    documents_to_insert = []

    for chunk, vector in zip(
        chunks,
        chunk_vectors
    ):

        page_number = chunk.metadata.get(
            "page",
            0
        )

        document = {

            "text": chunk.page_content,

            # Human-friendly page number
            "page": page_number + 1,

            "source": (
                document_name
                if document_name
                else chunk.metadata.get(
                    "source",
                    "Unknown"
                )
            ),

            "metadata": chunk.metadata,

            "embedding": vector
        }

        documents_to_insert.append(
            document
        )

    # -------------------------------------------------
    # 5. Save to MongoDB
    # -------------------------------------------------

    print(
        "\nSaving documents to MongoDB..."
    )

    if documents_to_insert:

        result = collection.insert_many(
            documents_to_insert
        )

        inserted_count = len(
            result.inserted_ids
        )

    else:

        inserted_count = 0

    print(
        f"{inserted_count} "
        "documents inserted successfully!"
    )

    return inserted_count


# -------------------------------------------------
# Main
# -------------------------------------------------

if __name__ == "__main__":

    PDF_PATH = (
        r"data\Leave-and-Holiday-Policy.pdf"
    )

    # Delete old documents before ingestion
    deleted = collection.delete_many({})

    print(
        f"Old documents deleted: "
        f"{deleted.deleted_count}"
    )

    count = ingest_pdf(
        PDF_PATH,
        document_name="Leave-and-Holiday-Policy.pdf"
    )

    print(
        f"\nIngestion completed."
        f"\nDocuments inserted: {count}"
    )

    # Verify
    total = collection.count_documents({})

    print(
        f"Documents in MongoDB: {total}"
    )

    client.close()

    print(
        "\nMongoDB connection closed."
    )