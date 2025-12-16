"""Initialize database tables."""

from sqlmodel import SQLModel

from remail.database.db import engine


def init_db():
    """Create all database tables."""
    SQLModel.metadata.create_all(engine)


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")
