"""
Configuration module for Spam Detection System
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.absolute()

# ==========================================
# Flask Configuration
# ==========================================

class Config:
    """Base configuration"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = False
    TESTING = False
    
    # Server settings
    HOST = '0.0.0.0'
    PORT = 5000
    
    # Request settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max request size
    JSON_SORT_KEYS = False
    
    # ==========================================
    # Model Configuration
    # ==========================================
    
    # Paths
    MODEL_DIR = os.path.join(BASE_DIR, 'models')
    MODEL_PATH = os.path.join(MODEL_DIR, 'spam_detector.pkl')
    DATA_PATH = os.path.join(BASE_DIR, '..', 'spam.csv')
    
    # Model parameters
    MODEL_TEST_SIZE = 0.2
    MODEL_RANDOM_STATE = 42
    
    # TF-IDF parameters
    TFIDF_MAX_FEATURES = 3000
    TFIDF_NGRAM_RANGE = (1, 2)
    TFIDF_STOP_WORDS = 'english'
    
    # Naive Bayes parameters
    NB_ALPHA = 1.0
    
    # ==========================================
    # Application Settings
    # ==========================================
    
    # Text constraints
    MAX_EMAIL_LENGTH = 5000
    MIN_EMAIL_LENGTH = 10
    
    # Prediction confidence threshold
    CONFIDENCE_THRESHOLD = 0.5
    
    # ==========================================
    # Logging Configuration
    # ==========================================
    
    LOG_FILE = os.path.join(BASE_DIR, 'app.log')
    LOG_LEVEL = 'INFO'


class DevelopmentConfig(Config):
    """Development configuration"""
    
    DEBUG = True
    TESTING = False
    
    # More verbose logging in development
    LOG_LEVEL = 'DEBUG'


class ProductionConfig(Config):
    """Production configuration"""
    
    DEBUG = False
    TESTING = False
    
    # Stricter settings for production
    SECRET_KEY = os.environ.get('SECRET_KEY')
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY environment variable must be set in production")
    
    # Optimize for production
    SEND_FILE_MAX_AGE_DEFAULT = 31536000  # 1 year
    
    LOG_LEVEL = 'WARNING'


class TestingConfig(Config):
    """Testing configuration"""
    
    DEBUG = True
    TESTING = True
    
    # Use in-memory testing paths
    MODEL_PATH = ':memory:'
    
    LOG_LEVEL = 'DEBUG'


# ==========================================
# Configuration Selection
# ==========================================

def get_config(env=None):
    """
    Get appropriate configuration based on environment
    
    Args:
        env (str): Environment name ('development', 'production', 'testing')
        
    Returns:
        Config: Configuration class
    """
    if env is None:
        env = os.environ.get('FLASK_ENV', 'development')
    
    config_map = {
        'development': DevelopmentConfig,
        'production': ProductionConfig,
        'testing': TestingConfig,
    }
    
    return config_map.get(env.lower(), DevelopmentConfig)


# ==========================================
# Model Training Configuration
# ==========================================

TRAINING_CONFIG = {
    'test_size': 0.2,
    'random_state': 42,
    'vectorizer_params': {
        'max_features': 3000,
        'stop_words': 'english',
        'lowercase': True,
        'ngram_range': (1, 2),
    },
    'classifier_params': {
        'alpha': 1.0,
    }
}

# ==========================================
# API Response Configuration
# ==========================================

API_RESPONSE_CONFIG = {
    'success_status': 200,
    'error_status': 400,
    'server_error_status': 500,
    'include_timestamps': True,
}

# ==========================================
# Email Classification Settings
# ==========================================

CLASSIFICATION_LABELS = {
    0: 'HAM (Not Spam)',
    1: 'SPAM',
}

CLASSIFICATION_COLORS = {
    0: '#10b981',  # Green for ham
    1: '#ef4444',  # Red for spam
}
