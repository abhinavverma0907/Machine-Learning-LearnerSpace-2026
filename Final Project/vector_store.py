import os
import json
from typing import List, Dict, Tuple

import numpy as np
import faiss

from config import VECTOR_STORE_DIR, TOP_K
from embedder import embed_texts, embed_query


class VectorStore:
    """FAISS-backed vector store with metadata persistence."""

    def __init__(self, store_dir: str = VECTOR_STORE_DIR):
        self.store_dir = store_dir
        self.index = None
        self.chunks_metadata: List[Dict] = [] 

        os.makedirs(self.store_dir, exist_ok=True)
        self._index_path = os.path.join(self.store_dir, "faiss.index")
        self._meta_path = os.path.join(self.store_dir, "metadata.json")

    def build_index(self, chunks: List[Dict]) -> None:
        """
        Embed all chunks and build a FAISS index.

        Args:
            chunks: List of dicts with 'chunk_id', 'source', 'content'.
        """
        texts = [c["content"] for c in chunks]
        print(f"[INFO] Embedding {len(texts)} chunks ...")
        embeddings = embed_texts(texts)

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings.astype(np.float32))
        self.chunks_metadata = chunks

        print(f"[SUCCESS] FAISS index built - {self.index.ntotal} vectors, dim={dim}")

    def search(self, query: str, top_k: int = TOP_K) -> List[Tuple[Dict, float]]:
        """
        Retrieve the top-k most relevant chunks for a query.

        Args:
            query: The user's question.
            top_k: Number of results to return.

        Returns:
            List of (chunk_metadata_dict, distance_score) tuples,
            ordered by relevance (lowest distance first).
        """
        if self.index is None:
            raise RuntimeError("Index not built. Call build_index() or load() first.")

        query_vec = embed_query(query).astype(np.float32)
        distances, indices = self.index.search(query_vec, top_k)

        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx < len(self.chunks_metadata):
                results.append((self.chunks_metadata[idx], float(dist)))
        return results

    def save(self) -> None:
        """Persist FAISS index and metadata to disk."""
        faiss.write_index(self.index, self._index_path)
        with open(self._meta_path, "w", encoding="utf-8") as f:
            json.dump(self.chunks_metadata, f, ensure_ascii=False, indent=2)
        print(f"[SUCCESS] Vector store saved to {self.store_dir}")

    def load(self) -> None:
        """Load a previously saved FAISS index and metadata."""
        if not os.path.exists(self._index_path):
            raise FileNotFoundError(f"No index found at {self._index_path}")
        self.index = faiss.read_index(self._index_path)
        with open(self._meta_path, "r", encoding="utf-8") as f:
            self.chunks_metadata = json.load(f)
        print(f"[SUCCESS] Loaded vector store - {self.index.ntotal} vectors")
