
from dotenv import load_dotenv
from db.create_db_container import ensure_postgres_container
from db.db_connection import get_db_connection
from db.create_table import create_table
from fetch_usa_news import fetch_usa_news
from db.insert_news import insert_news

def main():
    # Step 0: load env
    load_dotenv()

    # Step 1: ensure postgres container running
    ensure_postgres_container()

    # Step 2: connect to database
    connection = get_db_connection()

    # Step 3: create table if not exists
    create_table(connection)

    # Step 4: fetch news
    articles = fetch_usa_news()

    print(f"Fetched {len(articles)} articles")

    # Step 5: insert news into database
    insert_news(connection, articles)

    print("Done!")

if __name__ == "__main__":
    main()