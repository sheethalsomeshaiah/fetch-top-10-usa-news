from psycopg2.extras import execute_batch
from datetime import datetime

def insert_news(connection, articles):
    """
    Inserts news articles into usa_news table.
    Skips duplicates based on UNIQUE url.
    """

    insert_query = """
    INSERT INTO usa_news (title, source, published_at, url)
    VALUES (%(title)s, %(source)s, %(published_at)s, %(url)s)
    ON CONFLICT (url) DO NOTHING;
    """

    try:

        # Convert Mediastack format → PostgreSQL format
        cleaned_articles = []

        for article in articles:

            published_at = article.get("published_at")

            # Convert string → datetime
            if published_at:
                published_at = datetime.fromisoformat(
                    published_at.replace("Z", "+00:00")
                )

            cleaned_articles.append({
                "title": article.get("title"),
                "source": article.get("source"),
                "published_at": published_at,
                "url": article.get("url")
            })

        with connection.cursor() as cursor:

            # Count before insert
            cursor.execute("SELECT COUNT(*) FROM usa_news;")
            before_count = cursor.fetchone()[0]

            execute_batch(cursor, insert_query, cleaned_articles)

            # Count after insert
            cursor.execute("SELECT COUNT(*) FROM usa_news;")
            after_count = cursor.fetchone()[0]

            connection.commit()

            inserted = after_count - before_count

        print(f"{inserted} new articles inserted.")
        print(f"{len(cleaned_articles) - inserted} duplicates skipped.")

    except Exception as e:
        print("Error inserting news:", e)
        connection.rollback()