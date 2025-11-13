# Configuration settings for the application

class Config:
    DEBUG = True
    TESTING = False
    DATABASE_URI = 'sqlite:///account_book.db'
    SECRET_KEY = 'your_secret_key_here'
    ALLOWED_HOSTS = ['localhost', '127.0.0.1']
    
class DevelopmentConfig(Config):
    DEBUG = True

class TestingConfig(Config):
    TESTING = True
    DATABASE_URI = 'sqlite:///test_account_book.db'

class ProductionConfig(Config):
    DEBUG = False
    DATABASE_URI = 'mysql://user:password@localhost/account_book'  # Update with actual production database credentials

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig
}