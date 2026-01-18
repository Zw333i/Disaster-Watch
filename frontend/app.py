import os
import psycopg2
from flask import Flask, render_template
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
DB_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    return psycopg2.connect(DB_URL)

@app.route('/')
def index():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT place, magnitude, time, url FROM earthquakes ORDER BY time DESC LIMIT 50;")
        earthquakes = cur.fetchall()
        cur.close()
        conn.close()
        return render_template('index.html', earthquakes=earthquakes)
    except Exception as e:
        return f"Error connecting to database: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)