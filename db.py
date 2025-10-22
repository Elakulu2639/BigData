# connection.py
import os
import psycopg2
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_db_config():
    """Load database credentials from environment variables."""
    return {
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "host": os.getenv("DB_HOST"),
        "port": os.getenv("DB_PORT", "5432"),
    }

def get_connection():
    """Return a raw psycopg2 connection."""
    config = get_db_config()
    return psycopg2.connect(**config)

def get_engine() -> Engine:
    """Return a SQLAlchemy engine using environment variables."""
    config = get_db_config()
    url = (
        f"postgresql+psycopg2://{config['user']}:{config['password']}"
        f"@{config['host']}:{config['port']}/{config['dbname']}"
    )
    return create_engine(url)
