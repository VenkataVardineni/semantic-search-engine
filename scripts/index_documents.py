"""Script to index documents from a text file."""

import argparse
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.search.search_engine import SemanticSearchEngine


def load_documents(file_path: str) -> list:
    """Load documents from a text file (one document per line)."""
    with open(file_path, 'r', encoding='utf-8') as f:
        documents = [line.strip() for line in f if line.strip()]
    return documents


def main():
    parser = argparse.ArgumentParser(description="Index documents for semantic search")
    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="Path to input file with documents (one per line)"
    )
    parser.add_argument(
        "--index-dir",
        type=str,
        default="data/index",
        help="Directory to save index files (default: data/index)"
    )
    parser.add_argument(
        "--model",
        type=str,
        default="all-MiniLM-L6-v2",
        help="Sentence Transformer model name (default: all-MiniLM-L6-v2)"
    )
    
    args = parser.parse_args()
    
    print("Loading documents...")
    documents = load_documents(args.input)
    print(f"Loaded {len(documents)} documents")
    
    print("Initializing search engine...")
    engine = SemanticSearchEngine(model_name=args.model)
    
    print("Indexing documents...")
    engine.index_documents(documents, index_dir=args.index_dir)
    
    print("Indexing complete!")


if __name__ == "__main__":
    main()

