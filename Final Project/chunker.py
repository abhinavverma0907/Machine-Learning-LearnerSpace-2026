from typing import List, Dict
from config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP) -> List[str]:
    """
    Split text into overlapping chunks using a sliding window approach.

    Strategy:
      - Fixed-size character windows with overlap to preserve context
        across chunk boundaries.
      - Tries to break at sentence boundaries when possible.

    Args:
        text: The full text to split.
        chunk_size: Maximum characters per chunk.
        chunk_overlap: Number of overlapping characters between consecutive chunks.

    Returns:
        List of text chunks.
    """
    if not text or len(text) <= chunk_size:
        return [text] if text else []

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size

        if end < len(text):
            search_start = max(start, end - int(chunk_size * 0.2))
            last_period = text.rfind(".", search_start, end)
            last_question = text.rfind("?", search_start, end)
            last_exclaim = text.rfind("!", search_start, end)
            best_break = max(last_period, last_question, last_exclaim)
            if best_break > search_start:
                end = best_break + 1  # Include the punctuation

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        start = end - chunk_overlap

    return chunks


def chunk_documents(documents: List[Dict], chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP) -> List[Dict]:
    """
    Chunk all loaded documents and preserve source metadata.

    Args:
        documents: List of dicts with 'source' and 'content' keys.
        chunk_size: Maximum characters per chunk.
        chunk_overlap: Overlap between chunks.

    Returns:
        List of dicts with 'source', 'content' (chunk text), and 'chunk_id'.
    """
    all_chunks = []
    chunk_id = 0

    for doc in documents:
        chunks = chunk_text(doc["content"], chunk_size, chunk_overlap)
        for chunk in chunks:
            all_chunks.append({
                "chunk_id": chunk_id,
                "source": doc["source"],
                "content": chunk,
            })
            chunk_id += 1

    print(f"[SUCCESS] Created {len(all_chunks)} chunks from {len(documents)} documents.")
    return all_chunks
