import sqlite3

def connect():
    return sqlite3.connect("repairmate.db")

def create_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS customers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS devices(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        model TEXT,
        status TEXT,
        issue TEXT,
        technician TEXT
    )
    """)

    conn.commit()
    conn.close()
