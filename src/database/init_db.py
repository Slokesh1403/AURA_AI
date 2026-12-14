
from src.database.connection import engine, Base

# Import models so SQLAlchemy registers their tables
from src.database.models import Conversation, ChatMessage


def create_database_tables():
    """
    Create all registered database tables.
    """

    try:
        Base.metadata.create_all(bind=engine)

        print("Aura AI database tables created successfully!")

        print("Available tables:")

        for table_name in Base.metadata.tables:
            print(f"- {table_name}")

    except Exception as error:

        print("Database table creation failed!")
        print(error)


if __name__ == "__main__":
    create_database_tables()
