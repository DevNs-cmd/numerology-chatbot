import json
from typing import Dict, List
import numpy as np

class SimpleNumerologyRAG:
    """Simple RAG system for numerology knowledge"""
    
    def __init__(self):
        self.knowledge_base = self._build_knowledge_base()
    
    def _build_knowledge_base(self) -> List[Dict]:
        """Build knowledge base with embeddings"""
        return [
            {
                "category": "life_path",
                "content": "Life Path numbers 1-9 represent core life purposes and personality traits",
                "keywords": ["life path", "birth number", "purpose", "destiny"],
                "embedding": self._text_to_vector("life path birth number purpose destiny")
            },
            {
                "category": "compatibility", 
                "content": "Numerology compatibility analyzes relationship dynamics between Life Path numbers",
                "keywords": ["compatibility", "relationship", "partner", "love", "match"],
                "embedding": self._text_to_vector("compatibility relationship partner love match")
            },
            {
                "category": "calculation",
                "content": "Life Path calculation involves reducing birth date digits to single numbers",
                "keywords": ["calculate", "computation", "birth date", "how to"],
                "embedding": self._text_to_vector("calculate computation birth date how to")
            }
        ]
    
    def _text_to_vector(self, text: str) -> np.ndarray:
        """Simple text to vector conversion"""
        # Simple keyword-based vector (simplified for compatibility)
        words = text.lower().split()
        vector = np.zeros(100)  # Fixed size vector
        
        for i, word in enumerate(words):
            if i < len(vector):
                vector[i] = hash(word) % 10  # Simple hash-based value
        
        return vector
    
    def retrieve_relevant_knowledge(self, query: str, user_context: Dict) -> str:
        """Retrieve relevant knowledge based on query"""
        query_vector = self._text_to_vector(query.lower())
        relevant_items = []
        
        for item in self.knowledge_base:
            # Simple cosine similarity (simplified)
            similarity = self._cosine_similarity(query_vector, item["embedding"])
            if similarity > 0.3:  # Threshold
                relevant_items.append((item, similarity))
        
        # Sort by similarity
        relevant_items.sort(key=lambda x: x[1], reverse=True)
        
        if relevant_items:
            return f"Based on numerology principles: {relevant_items[0][0]['content']}"
        
        return "Numerology offers insights into life patterns through numbers."

    def _cosine_similarity(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
        """Calculate cosine similarity between two vectors"""
        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return dot_product / (norm1 * norm2)
