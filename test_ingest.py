from ingest import ingest_pdf
from database import delete_all_documents


PDF_PATH = r"data\Leave-and-Holiday-Policy.pdf"


if __name__ == "__main__":

    print("=" * 60)
    print("PDF INGESTION TEST")
    print("=" * 60)

    # Delete old documents
    delete_all_documents()

    # Ingest PDF
    count = ingest_pdf(
        PDF_PATH,
        document_name="Leave-and-Holiday-Policy.pdf"
    )

    print("\n" + "=" * 60)
    print("INGESTION COMPLETE")
    print("=" * 60)

    print(
        f"Documents inserted: {count}"
    )