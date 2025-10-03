# backend/config.py

import os
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# Find the absolute path of the root directory
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """Base configuration class."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-hard-to-guess-string'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    # Use SQLite for easy local development. The database file will be in the `instance` folder.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'instance', 'bdm.db')

class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    # In production, you should use a robust database like PostgreSQL.
    # The DATABASE_URL would be provided by your hosting service (e.g., Heroku, Render).
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')

# A dictionary to access the config classes by name
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}