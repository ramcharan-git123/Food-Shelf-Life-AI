"""
Vector Store Module
Handles FAISS vector database operations
"""

import os
import pickle
import numpy as np
import faiss
from typing import List, Dict, Tuple
from pathlib import Path


class FAISSVectorStore:
    """FAISS-based vector database for storing and retrieving document embeddings"""
    
    def __init__(self, dimension: int, index_dir: str = "vector_db"):
        """
        Initialize FAISS vector store
        
        Args:
            dimension: Dimension of embeddings
            index_dir: Directory to store index files
        """
        self.dimension = dimension
        self.index_dir = Path(index_dir)
        self.index_dir.mkdir(exist_ok=True)
        
        # Initialize FAISS index (using Inner Product for cosine similarity)
        # Since embeddings are normalized, inner product = cosine similarity
        self.index = faiss.IndexFlatIP(dimension)
        
        # Store metadata for each document
        self.metadata = []
        self.index_path = self.index_dir / "faiss_index.idx"
        self.metadata_path = self.index_dir / "metadata.pkl"
    
    def add_documents(self, embeddings: np.ndarray, metadata: List[Dict]):
        """
        Add documents to the vector store
        
        Args:
            embeddings: numpy array of embeddings (n, dimension)
            metadata: List of metadata dictionaries for each embedding
        """
        if len(embeddings) != len(metadata):
            raise ValueError("Number of embeddings must match number of metadata entries")
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(embeddings)
        
        # Add to index
        self.index.add(embeddings)
        
        # Store metadata
        self.metadata.extend(metadata)
    
    def search(self, query_embedding: np.ndarray, k: int = 5) -> List[Tuple[Dict, float]]:
        """
        Search for similar documents
        
        Args:
            query_embedding: Query embedding (1, dimension) or (dimension,)
            k: Number of results to return
        
        Returns:
            List of tuples (metadata, similarity_score)
        """
        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)
        
        # Normalize query embedding
        faiss.normalize_L2(query_embedding)
        
        # Search
        similarities, indices = self.index.search(query_embedding, min(k, self.index.ntotal))
        
        results = []
        for i, (similarity, idx) in enumerate(zip(similarities[0], indices[0])):
            if idx != -1:  # Valid index
                results.append((self.metadata[idx], float(similarity)))
        
        return results
    
    def save(self):
        """Save index and metadata to disk"""
        faiss.write_index(self.index, str(self.index_path))
        with open(self.metadata_path, 'wb') as f:
            pickle.dump(self.metadata, f)
        print(f"Vector store saved to {self.index_dir}")
    
    def load(self) -> bool:
        """
        Load index and metadata from disk
        
        Returns:
            True if loaded successfully, False otherwise
        """
        if not self.index_path.exists() or not self.metadata_path.exists():
            return False
        
        self.index = faiss.read_index(str(self.index_path))
        with open(self.metadata_path, 'rb') as f:
            self.metadata = pickle.load(f)
        
        print(f"Vector store loaded from {self.index_dir}")
        return True
    
    def get_stats(self) -> Dict:
        """Get statistics about the vector store"""
        return {
            "total_documents": self.index.ntotal,
            "embedding_dimension": self.dimension,
            "index_type": type(self.index).__name__
        }
    
    def clear(self):
        """Clear all documents from the store"""
        self.index.reset()
        self.metadata = []
