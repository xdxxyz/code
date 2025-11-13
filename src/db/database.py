from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///bookkeeping.db"  # You can change this to your preferred database

# Create a new SQLAlchemy engine instance
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Create a base class for declarative models
Base = declarative_base()

# Create a configured "Session" class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Initialize the database and create tables."""
    # Import all models here to ensure they are registered with the Base
    from ..models.user import User
    from ..models.transaction import Transaction
    from ..models.tag import Tag
    from ..models.template import Template
    from ..models.debt import Debt
    from ..models.report import ReportGenerator

    # Create all tables in the database
    Base.metadata.create_all(bind=engine)

def get_db():
    """Get a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()