import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine, URL


def get_engine() -> Engine:
    """
    Create and return a SQLAlchemy engine for the PostgreSQL database.

    Database credentials are loaded from environment variables.
    """

    load_dotenv()

    # Retrieve database configuration
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT")
    db_name = os.getenv("DB_NAME")
    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")

    # Validate configuration
    required_settings = {
        "DB_HOST": db_host,
        "DB_PORT": db_port,
        "DB_NAME": db_name,
        "DB_USER": db_user,
        "DB_PASSWORD": db_password,
    }

    missing_settings = [
        key for key, value in required_settings.items() if not value
    ]

    if missing_settings:
        raise ValueError(
            f"Missing database configuration: {', '.join(missing_settings)}"
        )

    # Construct database URL
    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=db_user,
        password=db_password,
        host=db_host,
        port=int(db_port),
        database=db_name,
    )

    # Create SQLAlchemy engine
    engine = create_engine(
        database_url,
        pool_pre_ping=True
    )

    return engine