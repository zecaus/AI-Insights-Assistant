"""Seed database — Load CSV files into SQLite."""
import os
import sys
import csv
import sqlite3

# Add parent dir to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.database import get_engine, init_db


def seed_database():
    """Load all CSV files into SQLite database."""
    db_path = os.path.join(os.path.dirname(__file__), "entertainment.db")
    csv_dir = os.path.join(os.path.dirname(__file__), "csv")
    
    # Remove existing DB
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"Removed existing database: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables
    tables = {
        "movies": """
            CREATE TABLE movies (
                movie_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                release_date TEXT,
                budget REAL,
                revenue REAL,
                rating REAL,
                status TEXT
            )
        """,
        "viewers": """
            CREATE TABLE viewers (
                viewer_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER,
                gender TEXT,
                city TEXT,
                subscription_tier TEXT,
                signup_date TEXT
            )
        """,
        "watch_activity": """
            CREATE TABLE watch_activity (
                activity_id INTEGER PRIMARY KEY,
                viewer_id INTEGER,
                movie_id INTEGER,
                watch_date TEXT,
                watch_duration_min INTEGER,
                completed INTEGER,
                device TEXT
            )
        """,
        "reviews": """
            CREATE TABLE reviews (
                review_id INTEGER PRIMARY KEY,
                viewer_id INTEGER,
                movie_id INTEGER,
                rating INTEGER,
                review_text TEXT,
                review_date TEXT
            )
        """,
        "marketing_spend": """
            CREATE TABLE marketing_spend (
                campaign_id INTEGER PRIMARY KEY,
                movie_id INTEGER,
                channel TEXT,
                spend REAL,
                impressions INTEGER,
                clicks INTEGER,
                conversions INTEGER,
                month TEXT
            )
        """,
        "regional_performance": """
            CREATE TABLE regional_performance (
                region_id INTEGER PRIMARY KEY,
                city TEXT,
                movie_id INTEGER,
                views INTEGER,
                revenue REAL,
                month TEXT
            )
        """
    }
    
    for table_name, create_sql in tables.items():
        cursor.execute(create_sql)
        print(f"Created table: {table_name}")
    
    # Load CSV data
    for table_name in tables.keys():
        csv_path = os.path.join(csv_dir, f"{table_name}.csv")
        if not os.path.exists(csv_path):
            print(f"WARNING: CSV not found: {csv_path}")
            continue
        
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            if not rows:
                continue
            
            columns = list(rows[0].keys())
            placeholders = ", ".join(["?"] * len(columns))
            col_names = ", ".join(columns)
            
            for row in rows:
                values = [row[col] for col in columns]
                cursor.execute(f"INSERT INTO {table_name} ({col_names}) VALUES ({placeholders})", values)
        
        print(f"Loaded {len(rows)} rows into {table_name}")
    
    conn.commit()
    conn.close()
    print(f"\nDatabase seeded successfully: {db_path}")


if __name__ == "__main__":
    seed_database()
