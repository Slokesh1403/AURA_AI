
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Load environment variables
load_dotenv()


# Read PostgreSQL connection URL
DATABASE_URL = os.getenv("DATABASE_URL")


# Validate database configuration
if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL is missing. "
        "Please configure it in your .env file."
    )


# Create SQLAlchemy database engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=False
)


# Create database session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Create base class for database models
Base = declarative_base()


def get_database_session():
    """
    Provide a database session and close it safely.
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
def initialize_database():
    """
    Create all database tables if they do not exist.
    """

    from src.database.models import Conversation, ChatMessage

    Base.metadata.create_all(bind=engine)