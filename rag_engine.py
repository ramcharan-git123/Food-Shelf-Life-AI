"""
RAG Engine Wrapper
Provides easy access to the RAG system for the Streamlit app
"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from src.rag import RAGEngine
from src.embeddings import EmbeddingModel
from src.vector_store import FAISSVectorStore
import os


def load_rag_system():
    """
    Load and initialize the RAG system
    
    Returns:
        Function that processes queries
    """
    # Initialize components
    embedding_model = EmbeddingModel()
    vector_store = FAISSVectorStore(embedding_model.get_embedding_dim())
    
    # Try to load existing vector database
    if not vector_store.load():
        # If database doesn't exist, initialize it
        print("Vector database not found. Initializing...")
        from utils.initialize_db import initialize_vector_database
        vector_store, embedding_model = initialize_vector_database()
    
    # Initialize RAG engine
    rag_engine = RAGEngine(embedding_model, vector_store)
    
    # Return a function that matches the old API
    def process_query(input_data: dict) -> dict:
        """Process query using RAG engine"""
        food = input_data.get("food", "")
        climate = input_data.get("climate", "")
        duration = input_data.get("duration", "")
        
        # Build query
        query = f"{food} storage in {climate} climate for {duration}"
        
        # Generate response
        result = rag_engine.generate_response(
            query=query,
            food=food,
            climate=climate,
            duration=duration,
            k=3
        )
        
        return result
    
    return process_query
