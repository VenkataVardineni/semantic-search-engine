"""Document embedding using Sentence Transformers."""

from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List


class DocumentEmbedder:
    """Handles document embedding using Sentence Transformers."""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the embedder with a Sentence Transformer model.
        
        Args:
            model_name: Name of the Sentence Transformer model to use
        """
        self.model = SentenceTransformer(model_name)
        self.model_name = model_name
    
    def embed_documents(self, documents: List[str]) -> np.ndarray:
        """
        Embed a list of documents.
        
        Args:
            documents: List of document texts to embed
            
        Returns:
            numpy array of embeddings with shape (num_documents, embedding_dim)
        """
        embeddings = self.model.encode(
            documents,
            convert_to_numpy=True,
            show_progress_bar=True
        )
        return embeddings
    
    def embed_query(self, query: str) -> np.ndarray:
        """
        Embed a single query.
        
        Args:
            query: Query text to embed
            
        Returns:
            numpy array of embedding with shape (embedding_dim,)
        """
        embedding = self.model.encode(
            query,
            convert_to_numpy=True
        )
        return embedding
    
    def get_embedding_dimension(self) -> int:
        """Get the dimension of embeddings produced by this model."""
        return self.model.get_sentence_embedding_dimension()

