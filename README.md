# Semantic Search Engine

A powerful vector-based semantic search engine that enables natural language queries over document collections. Built with Sentence Transformers and FAISS, this project provides both CLI and API interfaces for semantic search, serving as a foundation for RAG (Retrieval-Augmented Generation) applications.

## Features

- **Semantic Search**: Find documents based on meaning and context, not just keyword matching
- **Vector Embeddings**: Uses state-of-the-art Sentence Transformers for high-quality text embeddings
- **Efficient Indexing**: FAISS-based indexing for fast similarity search over large document collections
- **CLI Interface**: Command-line tool for easy document indexing and searching
- **REST API**: FastAPI-based web service for integration into applications
- **Docker Support**: Containerized deployment for easy setup and scaling
- **Extensible**: Easy to plug in any text corpus and get semantic search capabilities

## Tech Stack

- **Python 3.10+**: Core programming language
- **Sentence Transformers**: For generating semantic embeddings (all-MiniLM-L6-v2 model)
- **FAISS (Facebook AI Similarity Search)**: Efficient vector similarity search and clustering
- **FastAPI**: Modern, fast web framework for building the REST API
- **Uvicorn**: ASGI server for running the FastAPI application
- **NumPy**: Numerical computing for vector operations
- **Docker**: Containerization for deployment

## Project Structure

```
semantic-search-engine/
├── data/
│   ├── index/              # FAISS index and metadata storage
│   └── sample_documents.txt # Example documents
├── src/
│   ├── indexing/
│   │   ├── embedder.py     # Document embedding using Sentence Transformers
│   │   └── indexer.py      # FAISS index management
│   ├── search/
│   │   └── search_engine.py # Main search engine interface
│   └── api/
│       └── app.py          # FastAPI application
├── scripts/
│   ├── index_documents.py  # Script to index documents
│   └── search.py          # CLI search script
├── Dockerfile             # Docker configuration
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── SETUP.md              # Setup instructions
```

## Functionalities

### 1. Document Indexing
- Load documents from text files (one document per line)
- Generate semantic embeddings using Sentence Transformers
- Build and save FAISS index for fast retrieval
- Store document metadata for result display

### 2. Semantic Search (CLI)
- Search indexed documents using natural language queries
- Retrieve top-k most semantically similar documents
- Display results with similarity scores and rankings
- Support for JSON output format

### 3. Semantic Search API
- RESTful API endpoint for programmatic access
- POST `/semantic-search` endpoint for querying
- Health check endpoint for monitoring
- Automatic index loading on startup

### 4. Docker Deployment
- Containerized application for easy deployment
- Pre-configured environment
- Production-ready API server

## Quick Start

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Index documents**:
   ```bash
   python scripts/index_documents.py --input data/sample_documents.txt
   ```

3. **Search via CLI**:
   ```bash
   python scripts/search.py "machine learning"
   ```

4. **Start API server**:
   ```bash
   python -m uvicorn src.api.app:app --reload
   ```

5. **Query API**:
   ```bash
   curl -X POST "http://localhost:8000/semantic-search" \
        -H "Content-Type: application/json" \
        -d '{"query": "machine learning", "k": 5}'
   ```

For detailed setup instructions, see [SETUP.md](SETUP.md).

## Use Cases

- **Document Search**: Find relevant documents from large text collections
- **RAG Applications**: Foundation for retrieval-augmented generation systems
- **Knowledge Bases**: Semantic search over knowledge repositories
- **Content Recommendation**: Find similar content based on meaning
- **Question Answering**: Retrieve relevant context for QA systems

## License

This project is open source and available for use in your applications.

