# USA News

Fetch US business news from the [Mediastack](https://mediastack.com/) API and store them in a PostgreSQL database. The project ensures a PostgreSQL container is running (via Docker), creates the schema, and can fetch and display headlines.

## Prerequisites

- **Python 3** (3.8+)
- **Docker** (for running PostgreSQL)
- **Mediastack API key** — get one at [mediastack.com](https://mediastack.com/)

## Setup

1. **Clone and enter the project**
   ```bash
   cd USA_NEWS
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure environment variables**  
   Create a `.env` file in the project root with:

   | Variable | Description |
   |----------|-------------|
   | `MEDIASTACK_API_KEY` | Your Mediastack API key |
   | `MEDIASTACK_URL` | Mediastack API base URL (e.g. `http://api.mediastack.com/v1/news`) |
   | `DB_HOST` | PostgreSQL host (e.g. `localhost`) |
   | `DB_PORT` | PostgreSQL port (e.g. `5432`) |
   | `DB_NAME` | Database name |
   | `DB_USER` | Database user |
   | `DB_PASSWORD` | Database password |

## Usage

Run the main script. It will:

1. Start or create a PostgreSQL Docker container (`my_postgres_db`)
2. Connect to the database (with retries until it’s ready)
3. Create the `usa_news` table if it doesn’t exist
4. Expose logic to fetch US business news (you can call `fetch_usa_news()` from your code or extend the script to insert into the DB)

```bash
python fetch_usa_news.py
```

To fetch and print news from your own code:

```python
from fetch_usa_news import fetch_usa_news

articles = fetch_usa_news(limit=10)  # Returns list of article dicts
```

## Project structure

```
USA_NEWS/
├── fetch_usa_news.py    # Entry point: DB setup + news fetching
├── db/
│   ├── create_db_container.py  # Ensures PostgreSQL Docker container is running
│   ├── db_connection.py        # PostgreSQL connection with retries
│   └── create_table.py         # Creates usa_news table
├── requirements.txt
├── .env                        # Your config (do not commit)
└── README.md
```

## Database table

The `usa_news` table:

| Column       | Type      |
|-------------|-----------|
| id          | SERIAL PK |
| title       | TEXT      |
| source      | TEXT      |
| published_at| TIMESTAMP |
| url         | TEXT (UNIQUE) |
| created_at  | TIMESTAMP (default: now) |

## License

Use and modify as needed for your project.
