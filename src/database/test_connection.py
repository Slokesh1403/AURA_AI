
from sqlalchemy import text
from src.database.connection import engine


def test_database_connection():

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT version();")
            )

            version = result.fetchone()[0]

            print("PostgreSQL connection successful!")
            print("Database version:")
            print(version)

    except Exception as error:

        print("PostgreSQL connection failed!")
        print(error)


if __name__ == "__main__":
    test_database_connection()
