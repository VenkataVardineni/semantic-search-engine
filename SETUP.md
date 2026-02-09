# Setup Instructions

This guide will help you set up and run the Semantic Search Engine on your system.

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git (for cloning the repository)
- Docker (optional, for containerized deployment)

## Installation Steps

### 1. Clone the Repository

```bash
git clone <repository-url>
cd semantic-search-engine
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- sentence-transformers
- faiss-cpu
- numpy
- fastapi
- uvicorn
- pydantic
- python-dotenv

**Note**: The first time you run the application, Sentence Transformers will download the model (all-MiniLM-L6-v2) automatically. This is a one-time download (~80MB).

### 4. Prepare Your Documents

Create a text file with your documents, one document per line. You can use the provided sample:

```bash
# Use the sample documents
cat data/sample_documents.txt
```

Or create your own file:

```bash
# Create your document file
echo "Your first document text here" > data/my_documents.txt
echo "Your second document text here" >> data/my_documents.txt
# ... add more documents
```

### 5. Index Documents

Index your documents to create the searchable index:

```bash
python scripts/index_documents.py --input data/sample_documents.txt --index-dir data/index
```

**Options**:
- `--input`: Path to your document file (required)
- `--index-dir`: Directory to save index files (default: `data/index`)
- `--model`: Sentence Transformer model name (default: `all-MiniLM-L6-v2`)

The indexing process will:
1. Load all documents from the input file
2. Generate embeddings using Sentence Transformers
3. Build a FAISS index
4. Save the index and metadata to disk

**Expected output**: You should see progress bars and a confirmation message when indexing completes.

### 6. Search Documents (CLI)

Use the CLI to search your indexed documents:

```bash
python scripts/search.py "your search query here" --k 5
```

**Options**:
- `query`: Your search query (required)
- `--index-dir`: Directory containing index files (default: `data/index`)
- `--k`: Number of results to return (default: 5)
- `--model`: Sentence Transformer model name (default: `all-MiniLM-L6-v2`)
- `--json`: Output results in JSON format

**Example**:
```bash
python scripts/search.py "machine learning" --k 3
```

### 7. Start the API Server

Run the FastAPI server for programmatic access:

```bash
python -m uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

**API Endpoints**:
- `GET /`: API information
- `GET /health`: Health check
- `POST /semantic-search`: Perform semantic search

### 8. Test the API

**Using curl**:
```bash
curl -X POST "http://localhost:8000/semantic-search" \
     -H "Content-Type: application/json" \
     -d '{"query": "machine learning", "k": 5}'
```

**Using Python**:
```python
import requests

response = requests.post(
    "http://localhost:8000/semantic-search",
    json={"query": "machine learning", "k": 5}
)
print(response.json())
```

**Using the interactive API docs**:
Visit `http://localhost:8000/docs` in your browser for Swagger UI documentation.

## Docker Setup (Alternative)

### 1. Build Docker Image

```bash
docker build -t semantic-search-engine .
```

### 2. Run Container

```bash
docker run -p 8000:8000 -v $(pwd)/data:/app/data semantic-search-engine
```

**Note**: Make sure you have indexed documents before running the container, or mount a volume with your index files.

### 3. Index Documents in Container

If you need to index documents inside the container:

```bash
# Run container interactively
docker run -it -v $(pwd)/data:/app/data semantic-search-engine bash

# Inside container, index documents
python scripts/index_documents.py --input data/sample_documents.txt
```

## Using Your Own Document Corpus

To use your own text corpus:

1. **Prepare your documents**: Create a text file with one document per line
   ```bash
   # Example: documents.txt
   echo "Document 1 text" > documents.txt
   echo "Document 2 text" >> documents.txt
   ```

2. **Index the documents**:
   ```bash
   python scripts/index_documents.py --input documents.txt
   ```

3. **Search**:
   ```bash
   python scripts/search.py "your query"
   ```

The system will automatically:
- Generate embeddings for all documents
- Build an efficient search index
- Enable semantic search over your corpus

## Troubleshooting

### Issue: Model download fails
**Solution**: Ensure you have internet connection. The model is downloaded from Hugging Face on first use.

### Issue: Index not found error
**Solution**: Make sure you've run the indexing script before searching:
```bash
python scripts/index_documents.py --input your_documents.txt
```

### Issue: Memory errors with large documents
**Solution**: 
- Process documents in batches
- Use a smaller model (e.g., `all-MiniLM-L6-v2` is already quite efficient)
- Consider using FAISS with GPU support (`faiss-gpu`) if available

### Issue: Port 8000 already in use
**Solution**: Use a different port:
```bash
uvicorn src.api.app:app --port 8001
```

## Next Steps

- Explore different Sentence Transformer models for better accuracy
- Integrate with your application using the REST API
- Scale the system for larger document collections
- Add features like document filtering, faceted search, etc.

## Support

For issues or questions, please refer to the project repository or documentation.

