import os
from datetime import timedelta

class Config:
    """Advanced configuration settings for Numerology Chatbot"""
    
    # Flask Settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'numerology-advanced-secret-2024'
    DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'
    
    # Model Settings
    MODEL_NAME = "microsoft/DialoGPT-large"
    MODEL_CACHE_DIR = "./models/fine_tuned_model"
    RAG_EMBEDDING_MODEL = "all-mpnet-base-v2"
    
    # Subscription Settings
    FREE_MESSAGES_LIMIT = 10
    SUBSCRIPTION_PLANS = {
        'basic': {'messages': 100, 'price': 9.99},
        'premium': {'messages': float('inf'), 'price': 19.99},
        'enterprise': {'messages': float('inf'), 'price': 49.99}
    }
    
    # Database Settings
    DATABASE_PATH = "database/users.db"
    KNOWLEDGE_DB_PATH = "database/numerology_knowledge.db"
    
    # RAG Settings
    SIMILARITY_THRESHOLD = 0.6
    MAX_RETRIEVAL_RESULTS = 5
    
    # Session Settings
    SESSION_TIMEOUT = timedelta(hours=24)
    
    # API Settings
    MAX_RESPONSE_LENGTH = 500
    TEMPERATURE = 0.7
    TOP_P = 0.9
    TOP_K = 50
    
    @classmethod
    def get_database_url(cls):
        return f"sqlite:///{cls.DATABASE_PATH}"
