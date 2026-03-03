import os
import time
import psycopg2  # type: ignore[import-untyped]
from dotenv import load_dotenv


def get_db_connection(max_retries=30, retry_delay_seconds=2):
    """
    Connect to PostgreSQL using .env variables.
    Retries until the database is ready (e.g. container still starting).
    Returns a connection object, or None if still unavailable after all retries.
    """
    load_dotenv()

    for attempt in range(1, max_retries + 1):
        try:
            connection = psycopg2.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                database=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD")
            )
            print("Database connected successfully")
            return connection
        except Exception as e:
            if attempt < max_retries:
                print(
                    f"Database not ready (attempt {attempt}/{max_retries}), "
                    f"retrying in {retry_delay_seconds}s: {e}"
                )
                time.sleep(retry_delay_seconds)
            else:
                print("Error connecting to database after all retries:", e)
                return None
    return None