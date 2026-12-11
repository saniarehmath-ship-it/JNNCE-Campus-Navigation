import sqlite3

DATABASE = "campus.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS facilities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            latitude REAL,
            longitude REAL
        )
    """)

    connection.commit()
    connection.close()


def add_facility(name, category, latitude=None, longitude=None):
    connection = get_connection()

    connection.execute(
        """INSERT INTO facilities
        (name, category, latitude, longitude)
        VALUES (?, ?, ?, ?)""",
        (name, category, latitude, longitude)
    )

    connection.commit()
    connection.close()


def get_all_facilities():
    connection = get_connection()

    facilities = connection.execute(
        "SELECT * FROM facilities"
    ).fetchall()

    connection.close()

    return [dict(facility) for facility in facilities]


def search_facilities(query):
    connection = get_connection()

    results = connection.execute(
        """SELECT * FROM facilities
        WHERE name LIKE ? OR category LIKE ?""",
        (f"%{query}%", f"%{query}%")
    ).fetchall()

    connection.close()

    return [dict(facility) for facility in results]


if __name__ == "__main__":
    create_tables()