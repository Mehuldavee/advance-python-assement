import re
import sqlite3

def search(pattern):
    conn = sqlite3.connect("repairmate.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM devices")
    rows = cur.fetchall()

    result = []
    for r in rows:
        if re.search(pattern, str(r), re.IGNORECASE):
            result.append(r)

    conn.close()
    return result
