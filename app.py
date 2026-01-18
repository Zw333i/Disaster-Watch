import os
import psycopg2
from flask import Flask

app = Flask(__name__)
DB_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    conn = psycopg2.connect(DB_URL)
    return conn

@app.route('/')
def hello():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('CREATE TABLE IF NOT EXISTS disasters (id SERIAL PRIMARY KEY, title TEXT, type TEXT);')

    cur.execute("INSERT INTO disasters (title, type) VALUES ('Test Earthquake', 'Earthquake')")
    conn.commit()

    cur.execute('SELECT * FROM disasters;')
    rows = cur.fetchall()
    
    cur.close()
    conn.close()
    
    return f"Database Connected! Recent Alerts: {rows}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)