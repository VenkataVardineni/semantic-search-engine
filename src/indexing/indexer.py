"""FAISS indexer for storing and retrieving document embeddings."""

import faiss
import numpy as np
import pickle
import json
from pathlib import Path
from typing import List, Tuple, Dict
import os


class FAISSIndexer:
    """Manages FAISS index for semantic search."""
    
    def __init__(self, embedding_dim: int, index_type: str = "L2"):
        """
        Initialize FAISS indexer.
        
        Args:
            embedding_dim: Dimension of the embeddings
            index_type: Type of distance metric ("L2" or "cosine")
        """
        self.embedding_dim = embedding_dim
        self.index_type = index_type
        
        # Create FAISS index
        if index_type == "cosine":
            # For cosine similarity, we use inner product on normalized vectors
            self.index = faiss.IndexFlatIP(embedding_dim)
        else:
            # L2 distance (Euclidean)
            self.index = faiss.IndexFlatL2(embedding_dim)
        
        self.metadata = []  # Store document metadata (text, id, etc.)
        self.normalize = (index_type == "cosine")
    
    def add_documents(self, embeddings: np.ndarray, documents: List[str], 
                     document_ids: List[str] = None):
        """
        Add documents to the index.
        
        Args:
            embeddings: numpy array of embeddings (num_docs, embedding_dim)
            documents: List of document texts
            document_ids: Optional list of document IDs
        """
        if len(embeddings) != len(documents):
            raise ValueError("Number of embeddings must match number of documents")
        
        # Normalize for cosine similarity
        if self.normalize:
            faiss.normalize_L2(embeddings)
        
        # Add to FAISS index
        self.index.add(embeddings.astype('float32'))
        
        # Store metadata
        if document_ids is None:
            document_ids = [f"doc_{i}" for i in range(len(documents))]
        
        for i, (doc_id, doc_text) in enumerate(zip(document_ids, documents)):
            self.metadata.append({
                "id": doc_id,
                "text": doc_text,
                "index": len(self.metadata)
            })
    
    def search(self, query_embedding: np.ndarray, k: int = 5) -> List[Dict]:
        """
        Search for similar documents.
        
        Args:
            query_embedding: Query embedding vector
            k: Number of top results to return
            
        Returns:
            List of dictionaries with document info and similarity score
        """
        if self.index.ntotal == 0:
            return []
        
        # Normalize query for cosine similarity
        if self.normalize:
            query_embedding = query_embedding.copy()
            query_embedding = query_embedding.reshape(1, -1)
            faiss.normalize_L2(query_embedding)
            query_embedding = query_embedding.flatten()
        
        query_embedding = query_embedding.reshape(1, -1).astype('float32')
        
        # Search
        distances, indices = self.index.search(query_embedding, min(k, self.index.ntotal))
        
        # Format results
        results = []
        for i, (distance, idx) in enumerate(zip(distances[0], indices[0])):
            if idx < len(self.metadata):
                result = {
                    "document": self.metadata[idx]["text"],
                    "document_id": self.metadata[idx]["id"],
                    "score": float(distance) if self.index_type == "cosine" else float(distance),
                    "rank": i + 1
                }
                results.append(result)
        
        return results
    
    def save(self, index_path: str, metadata_path: str):
        """
        Save index and metadata to disk.
        
        Args:
            index_path: Path to save FAISS index
            metadata_path: Path to save metadata JSON
        """
        # Save FAISS index
        faiss.write_index(self.index, index_path)
        
        # Save metadata
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(self.metadata, f, indent=2, ensure_ascii=False)
    
    def load(self, index_path: str, metadata_path: str):
        """
        Load index and metadata from disk.
        
        Args:
            index_path: Path to FAISS index file
            metadata_path: Path to metadata JSON file
        """
        if not os.path.exists(index_path):
            raise FileNotFoundError(f"Index file not found: {index_path}")
        if not os.path.exists(metadata_path):
            raise FileNotFoundError(f"Metadata file not found: {metadata_path}")
        
        # Load FAISS index
        self.index = faiss.read_index(index_path)
        
        # Load metadata
        with open(metadata_path, 'r', encoding='utf-8') as f:
            self.metadata = json.load(f)
        
        # Determine index type from loaded index
        if isinstance(self.index, faiss.IndexFlatIP):
            self.index_type = "cosine"
            self.normalize = True
        else:
            self.index_type = "L2"
            self.normalize = False
    
    def get_stats(self) -> Dict:
        """Get statistics about the index."""
        return {
            "total_documents": self.index.ntotal,
            "embedding_dimension": self.embedding_dim,
            "index_type": self.index_type
        }

