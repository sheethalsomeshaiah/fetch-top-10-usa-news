def create_table(connection):
    """
    Creates usa_news table if it does not already exist.
    """

    if connection is None:
        print("No database connection. Cannot create table.")
        return

    create_table_query = """
    CREATE TABLE IF NOT EXISTS usa_news (
        id SERIAL PRIMARY KEY,
        title TEXT NOT NULL,
        source TEXT,
        published_at TIMESTAMP,
        url TEXT UNIQUE NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

    try:
        with connection.cursor() as cursor:
            cursor.execute(create_table_query)

        connection.commit()
        print("usa_news table is ready.")

    except Exception as e:
        print("Error creating table:", e)

        # safe rollback
        try:
            connection.rollback()
        except Exception:
            print("Rollback failed.")