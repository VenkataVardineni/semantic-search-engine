"""CLI script for semantic search."""

import argparse
import sys
import json
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.search.search_engine import SemanticSearchEngine


def main():
    parser = argparse.ArgumentParser(description="Semantic search CLI")
    parser.add_argument(
        "query",
        type=str,
        help="Search query"
    )
    parser.add_argument(
        "--index-dir",
        type=str,
        default="data/index",
        help="Directory containing index files (default: data/index)"
    )
    parser.add_argument(
        "--k",
        type=int,
        default=5,
        help="Number of results to return (default: 5)"
    )
    parser.add_argument(
        "--model",
        type=str,
        default="all-MiniLM-L6-v2",
        help="Sentence Transformer model name (default: all-MiniLM-L6-v2)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON"
    )
    
    args = parser.parse_args()
    
    # Initialize search engine
    engine = SemanticSearchEngine(model_name=args.model)
    
    # Load index
    try:
        engine.load_index(args.index_dir)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print(f"Please index documents first using scripts/index_documents.py")
        sys.exit(1)
    
    # Perform search
    results = engine.search(args.query, k=args.k)
    
    # Display results
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"\nSearch results for: '{args.query}'\n")
        print("=" * 80)
        for result in results:
            print(f"\nRank {result['rank']} (Score: {result['score']:.4f})")
            print(f"Document ID: {result['document_id']}")
            print(f"Text: {result['document'][:200]}..." if len(result['document']) > 200 else f"Text: {result['document']}")
            print("-" * 80)


if __name__ == "__main__":
    main()

