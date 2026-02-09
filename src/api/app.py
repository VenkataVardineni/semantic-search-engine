"""FastAPI application for semantic search API."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.search.search_engine import SemanticSearchEngine

app = FastAPI(
    title="Semantic Search API",
    description="Vector-based semantic search API using Sentence Transformers and FAISS",
    version="1.0.0"
)

# Global search engine instance
search_engine: Optional[SemanticSearchEngine] = None


class SearchRequest(BaseModel):
    """Request model for search endpoint."""
    query: str
    k: int = 5


class SearchResponse(BaseModel):
    """Response model for search endpoint."""
    query: str
    results: List[dict]
    total_results: int


@app.on_event("startup")
async def startup_event():
    """Initialize search engine on startup."""
    global search_engine
    index_dir = "data/index"
    
    try:
        search_engine = SemanticSearchEngine()
        search_engine.load_index(index_dir)
        print(f"Search engine initialized with index from {index_dir}")
    except FileNotFoundError:
        print(f"Warning: Index not found at {index_dir}. Please index documents first.")
        search_engine = None


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Semantic Search API",
        "version": "1.0.0",
        "endpoints": {
            "/semantic-search": "POST - Search for similar documents",
            "/health": "GET - Health check"
        }
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "index_loaded": search_engine is not None
    }


@app.post("/semantic-search", response_model=SearchResponse)
async def semantic_search(request: SearchRequest):
    """
    Perform semantic search over indexed documents.
    
    Args:
        request: Search request with query and k (number of results)
        
    Returns:
        Search results with ranked documents
    """
    if search_engine is None:
        raise HTTPException(
            status_code=503,
            detail="Search index not loaded. Please index documents first."
        )
    
    try:
        results = search_engine.search(request.query, k=request.k)
        
        return SearchResponse(
            query=request.query,
            results=results,
            total_results=len(results)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

