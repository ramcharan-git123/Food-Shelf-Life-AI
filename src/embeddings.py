"""
Embeddings Module
Handles text embedding generation using sentence transformers
"""

import numpy as np
from typing import List, Union
from sentence_transformers import SentenceTransformer
import torch


class EmbeddingModel:
    """Manages text embeddings using sentence transformers"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize embedding model
        
        Args:
            model_name: Name of the sentence transformer model
                       Options: 'all-MiniLM-L6-v2' (fast, 384 dims)
                               'all-mpnet-base-v2' (slower, 768 dims, better quality)
        """
        self.model_name = model_name
        print(f"Loading embedding model: {model_name}...")
        self.model = SentenceTransformer(model_name)
        self.embedding_dim = self.model.get_sentence_embedding_dimension()
        print(f"Model loaded! Embedding dimension: {self.embedding_dim}")
    
    def encode(self, texts: Union[str, List[str]], batch_size: int = 32) -> np.ndarray:
        """
        Generate embeddings for input text(s)
        
        Args:
            texts: Single string or list of strings
            batch_size: Batch size for encoding
        
        Returns:
            numpy array of embeddings
        """
        if isinstance(texts, str):
            texts = [texts]
        
        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=len(texts) > 10,
            convert_to_numpy=True,
            normalize_embeddings=True  # Normalize for cosine similarity
        )
        
        return embeddings.astype('float32')  # FAISS requires float32
    
    def get_embedding_dim(self) -> int:
        """Get the dimension of embeddings"""
        return self.embedding_dim
