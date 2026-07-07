from typing import List
import numpy as np
from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL

_model = None


def get_model() -> SentenceTransformer:
    """Load and cache the embedding model."""
    global _model
    if _model is None:
        print(f"[INFO] Loading embedding model: {EMBEDDING_MODEL} ...")
        _model = SentenceTransformer(EMBEDDING_MODEL)
        print("[SUCCESS] Embedding model loaded.")
    return _model


def embed_texts(texts: List[str], batch_size: int = 64) -> np.ndarray:
    """
    Encode a list of texts into embedding vectors.

    Args:
        texts: List of text strings to embed.
        batch_size: Batch size for encoding (larger = faster but more RAM).

    Returns:
        numpy array of shape (len(texts), embedding_dim).
    """
    model = get_model()
    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        show_progress_bar=True,
        convert_to_numpy=True,
    )
    return embeddings


def embed_query(query: str) -> np.ndarray:
    """
    Encode a single query string.

    Args:
        query: The user's question.

    Returns:
        numpy array of shape (1, embedding_dim).
    """
    model = get_model()
    embedding = model.encode([query], convert_to_numpy=True)
    return embedding
