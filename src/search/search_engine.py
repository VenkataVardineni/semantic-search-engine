"""Main search engine that combines embedding and indexing."""

from pathlib import Path
from typing import List, Dict
import os

from src.indexing.embedder import DocumentEmbedder
from src.indexing.indexer import FAISSIndexer


class SemanticSearchEngine:
    """Main interface for semantic search operations."""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2", 
                 index_type: str = "cosine"):
        """
        Initialize the search engine.
        
        Args:
            model_name: Sentence Transformer model name
            index_type: Distance metric type ("L2" or "cosine")
        """
        self.embedder = DocumentEmbedder(model_name)
        embedding_dim = self.embedder.get_embedding_dimension()
        self.indexer = FAISSIndexer(embedding_dim, index_type)
        self.model_name = model_name
    
    def index_documents(self, documents: List[str], 
                       document_ids: List[str] = None,
                       index_dir: str = "data/index"):
        """
        Index a collection of documents.
        
        Args:
            documents: List of document texts
            document_ids: Optional list of document IDs
            index_dir: Directory to save index files
        """
        print(f"Embedding {len(documents)} documents...")
        embeddings = self.embedder.embed_documents(documents)
        
        print("Adding documents to index...")
        self.indexer.add_documents(embeddings, documents, document_ids)
        
        # Save index
        Path(index_dir).mkdir(parents=True, exist_ok=True)
        index_path = os.path.join(index_dir, "faiss.index")
        metadata_path = os.path.join(index_dir, "metadata.json")
        
        print(f"Saving index to {index_dir}...")
        self.indexer.save(index_path, metadata_path)
        
        stats = self.indexer.get_stats()
        print(f"Indexed {stats['total_documents']} documents successfully!")
    
    def load_index(self, index_dir: str = "data/index"):
        """
        Load existing index from disk.
        
        Args:
            index_dir: Directory containing index files
        """
        index_path = os.path.join(index_dir, "faiss.index")
        metadata_path = os.path.join(index_dir, "metadata.json")
        
        print(f"Loading index from {index_dir}...")
        self.indexer.load(index_path, metadata_path)
        
        stats = self.indexer.get_stats()
        print(f"Loaded index with {stats['total_documents']} documents")
    
    def search(self, query: str, k: int = 5) -> List[Dict]:
        """
        Search for similar documents.
        
        Args:
            query: Natural language query
            k: Number of top results to return
            
        Returns:
            List of search results with documents and scores
        """
        query_embedding = self.embedder.embed_query(query)
        results = self.indexer.search(query_embedding, k)
        return results

