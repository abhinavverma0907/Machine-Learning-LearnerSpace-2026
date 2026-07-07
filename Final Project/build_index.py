import os
import sys

from config import DATA_RAW_DIR, DATA_PROCESSED_DIR
from data_loader import load_all_documents
from chunker import chunk_documents
from vector_store import VectorStore


def main():
    if not os.path.exists(DATA_RAW_DIR):
        os.makedirs(DATA_RAW_DIR, exist_ok=True)
        print(f"[INFO] Created data directory: {DATA_RAW_DIR}")
        print("   Please add your source documents (PDFs, .txt, .md) there and re-run.")
        sys.exit(1)

    files = os.listdir(DATA_RAW_DIR)
    if not files:
        print(f"[WARNING] No documents found in {DATA_RAW_DIR}")
        print("  Add at least 5 source documents and re-run.")
        sys.exit(1)

    # (Optional) Add URLs to scrape here:
    urls_to_scrape = []

    documents = load_all_documents(DATA_RAW_DIR, urls=urls_to_scrape if urls_to_scrape else None)

    if not documents:
        print("[ERROR] No documents were successfully loaded. Check your files.")
        sys.exit(1)

    chunks = chunk_documents(documents)

    store = VectorStore()
    store.build_index(chunks)
    store.save()

    print("\n[SUCCESS] Index built successfully! You can now run the app:")
    print("   streamlit run app.py")


if __name__ == "__main__":
    main()
