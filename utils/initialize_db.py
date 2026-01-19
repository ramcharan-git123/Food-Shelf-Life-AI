"""
Database Initialization Utility
Initializes the FAISS vector database with food shelf-life data
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_ingestion import DataIngestion
from src.embeddings import EmbeddingModel
from src.vector_store import FAISSVectorStore


def initialize_vector_database(force_rebuild: bool = False):
    """
    Initialize the FAISS vector database
    
    Args:
        force_rebuild: If True, rebuild the database even if it exists
    """
    print("=" * 60)
    print("Initializing Food Shelf-Life AI Vector Database")
    print("=" * 60)
    
    # Initialize components
    data_ingestion = DataIngestion()
    embedding_model = EmbeddingModel()
    vector_store = FAISSVectorStore(embedding_model.get_embedding_dim())
    
    # Check if database already exists
    if vector_store.load() and not force_rebuild:
        print("\n[INFO] Vector database already exists!")
        stats = vector_store.get_stats()
        print(f"   Documents: {stats['total_documents']}")
        print(f"   Dimension: {stats['embedding_dimension']}")
        return vector_store, embedding_model
    
    print("\n[1/4] Loading documents...")
    documents = data_ingestion.prepare_documents()
    print(f"   Loaded {len(documents)} documents")
    
    # Extract texts for embedding
    texts = [doc["text"] for doc in documents]
    
    print("\n[2/4] Generating embeddings...")
    embeddings = embedding_model.encode(texts)
    print(f"   Generated {len(embeddings)} embeddings")
    print(f"   Embedding dimension: {embeddings.shape[1]}")
    
    print("\n[3/4] Adding to vector database...")
    vector_store.add_documents(embeddings, documents)
    stats = vector_store.get_stats()
    print(f"   Added {stats['total_documents']} documents")
    
    print("\n[4/4] Saving vector database...")
    vector_store.save()
    
    print("\n[SUCCESS] Vector database initialized successfully!")
    print("=" * 60)
    
    return vector_store, embedding_model


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Initialize FAISS vector database")
    parser.add_argument(
        "--force-rebuild", 
        action="store_true", 
        help="Force rebuild even if database exists"
    )
    
    args = parser.parse_args()
    
    initialize_vector_database(force_rebuild=args.force_rebuild)
