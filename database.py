import sqlite3
from contextlib import closing

DB_NAME = "farm.db"


def run(query, params=()):
    """Run one query, save changes and return the cursor results."""
    with closing(sqlite3.connect(DB_NAME)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cur = conn.execute(query, params)
            rows = [dict(row) for row in cur.fetchall()]
            return rows, cur.lastrowid, cur.rowcount


def create_table():
    run("""
        CREATE TABLE IF NOT EXISTS harvests (
            harvest_id INTEGER PRIMARY KEY AUTOINCREMENT,
            crop_name TEXT NOT NULL,
            season TEXT NOT NULL,
            harvest_date TEXT NOT NULL,
            quantity_kg REAL NOT NULL CHECK (quantity_kg > 0)
        )
    """)


def add_record(crop_name, season, harvest_date, quantity_kg):
    _, new_id, _ = run(
        "INSERT INTO harvests (crop_name, season, harvest_date, quantity_kg) "
        "VALUES (?, ?, ?, ?)",
        (crop_name, season, harvest_date, quantity_kg),
    )
    return new_id


def view_records():
    rows, _, _ = run("SELECT * FROM harvests ORDER BY harvest_id")
    return rows


def update_record(harvest_id, crop_name, season, harvest_date, quantity_kg):
    _, _, count = run(
        "UPDATE harvests SET crop_name=?, season=?, harvest_date=?, quantity_kg=? "
        "WHERE harvest_id=?",
        (crop_name, season, harvest_date, quantity_kg, harvest_id),
    )
    return count > 0


def delete_record(harvest_id):
    _, _, count = run("DELETE FROM harvests WHERE harvest_id=?", (harvest_id,))
    return count > 0


if __name__ == "__main__":
    create_table()
    print("farm.db is ready")