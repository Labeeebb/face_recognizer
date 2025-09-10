import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a_default_secret_key'
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///./test.db'
    ALGORITHM = os.environ.get('ALGORITHM') or 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.environ.get('ACCESS_TOKEN_EXPIRE_MINUTES', 30))
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS') or '*'
    DEBUG = os.environ.get('DEBUG', 'False') == 'True'