"""
Data Ingestion Module
Handles loading and preprocessing of food shelf-life data
"""

import os
from typing import List, Dict
from pathlib import Path


class DataIngestion:
    """Handles data loading and preprocessing for food shelf-life information"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
    
    def load_text_file(self, filename: str) -> List[str]:
        """Load text file and return lines as list"""
        file_path = self.data_dir / filename
        if not file_path.exists():
            raise FileNotFoundError(f"Data file not found: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
        
        return lines
    
    def load_food_storage_rules(self) -> List[Dict[str, str]]:
        """Load and parse food storage rules into structured format"""
        lines = self.load_text_file("food_storage_rules.txt")
        
        documents = []
        for line in lines:
            # Create a structured document with metadata
            doc = {
                "text": line,
                "source": "food_storage_rules.txt",
                "type": "storage_rule"
            }
            documents.append(doc)
        
        return documents
    
    def chunk_text(self, text: str, chunk_size: int = 200, overlap: int = 50) -> List[str]:
        """Split text into chunks with overlap for better retrieval"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if chunk:
                chunks.append(chunk)
        
        return chunks
    
    def prepare_documents(self) -> List[Dict[str, str]]:
        """Prepare all documents for vectorization"""
        documents = self.load_food_storage_rules()
        
        # Add chunked versions for longer texts
        prepared_docs = []
        for doc in documents:
            if len(doc["text"]) > 200:
                chunks = self.chunk_text(doc["text"])
                for idx, chunk in enumerate(chunks):
                    prepared_docs.append({
                        "text": chunk,
                        "source": doc["source"],
                        "type": doc["type"],
                        "chunk_id": idx
                    })
            else:
                prepared_docs.append(doc)
        
        return prepared_docs
