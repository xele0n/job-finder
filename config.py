"""
Configuration management for LocalBiz Connect Pro
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration"""
    
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # Google Maps API
    GOOGLE_MAPS_API_KEY = os.getenv('GOOGLE_MAPS_API_KEY')
    
    # Database
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'localbiz.db')
    
    # Website Checker
    REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', '10'))
    MAX_BROKEN_LINKS_CHECK = int(os.getenv('MAX_BROKEN_LINKS_CHECK', '5'))
    
    # Search defaults
    DEFAULT_SEARCH_RADIUS = int(os.getenv('DEFAULT_SEARCH_RADIUS', '5000'))
    MAX_RESULTS_PER_TYPE = int(os.getenv('MAX_RESULTS_PER_TYPE', '15'))
    
    # Email defaults
    YOUR_NAME = os.getenv('YOUR_NAME', 'Ilya Movshin')
    YOUR_TITLE = os.getenv('YOUR_TITLE', 'IT Student & Web Developer')
    
    @classmethod
    def validate(cls):
        """Validate critical configuration"""
        if not cls.GOOGLE_MAPS_API_KEY:
            print("⚠️  WARNING: GOOGLE_MAPS_API_KEY not set!")
            print("   The search feature will not work without it.")
            print("   Get your API key from: https://console.cloud.google.com/apis/credentials")
            return False
        return True


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    FLASK_ENV = 'development'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    FLASK_ENV = 'production'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config(env=None):
    """Get configuration based on environment"""
    if env is None:
        env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])

