import sqlite3

db = sqlite3.connect("sos.db")
cur = db.cursor()

cur.execute("""
CREATE TABLE alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    latitude REAL,
    longitude REAL,
    time TEXT
)
""")

db.commit()
db.close()

print("Database and table created successfully!")
