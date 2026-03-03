import requests
import os
from dotenv import load_dotenv
from db.create_db_container import ensure_postgres_container
from db.db_connection import get_db_connection

from db.create_table import create_table

# Step 1: ensure DB exists
ensure_postgres_container()
connection = get_db_connection()

# Step 3: create table
create_table(connection)    

# Step 3: fetch and insert news

def fetch_usa_news(limit=10):
    """
    Fetch US business news from Mediastack API
    Returns list of articles
    """

    load_dotenv()

    API_KEY = os.getenv("MEDIASTACK_API_KEY")
    url = os.getenv("MEDIASTACK_URL")

    params = {
        "access_key": API_KEY,
        "countries": "us",
        "categories": "business",
        "languages": "en",
        "limit": limit,
        "sort": "published_desc"
    }

    print("Fetching news...")

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("API request failed:", response.status_code)
        return []

    data = response.json()

    articles = data.get("data", [])

    print(f"\nTop {len(articles)} US News Headlines:\n")

    for i, article in enumerate(articles, 1):
        title = article.get("title")
        source = article.get("source")
        published = article.get("published_at")
        link = article.get("url")

        print(f"{i}. {title}")
        print(f"   Source: {source}")
        print(f"   Published: {published}")
        print(f"   URL: {link}")
        print("-" * 60)

    return articles