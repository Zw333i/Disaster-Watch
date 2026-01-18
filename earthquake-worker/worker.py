import time
import requests
import os
import psycopg2
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
USGS_URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson"
DB_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    return psycopg2.connect(DB_URL)

def setup_database():
    """Creates the table if it doesn't exist yet."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS earthquakes (
            id TEXT PRIMARY KEY,
            place TEXT,
            magnitude REAL,
            time TIMESTAMP,
            url TEXT
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    print("Database setup complete.")

def fetch_and_save_quakes():
    print("Fetching data from USGS...")
    response = requests.get(USGS_URL)
    data = response.json()

    conn = get_db_connection()
    cur = conn.cursor()

    for feature in data['features']:
        props = feature['properties']
        quake_id = feature['id']
        place = props['place']
        mag = props['mag']
        timestamp = datetime.fromtimestamp(props['time'] / 1000.0)
        url = props['url']

        cur.execute("""
            INSERT INTO earthquakes (id, place, magnitude, time, url)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (id) DO NOTHING;
        """, (quake_id, place, mag, timestamp, url))
    
    conn.commit()
    cur.close()
    conn.close()
    print("Data saved to Supabase.")

if __name__ == "__main__":
    if not DB_URL:
        print("Error: DATABASE_URL is missing.")
    else:
        setup_database()
        while True:
            try:
                fetch_and_save_quakes()
            except Exception as e:
                print(f"Error: {e}")
            time.sleep(600)