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
            category TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Facilities table created successfully!")
def add_facility(name, category):
    connection = get_connection()

    connection.execute(
        "INSERT INTO facilities (name, category) VALUES (?, ?)",
        (name, category)
    )

    connection.commit()
    connection.close()

    print("Facility added successfully!")
def get_all_facilities():
    connection = get_connection()

    facilities = connection.execute(
        "SELECT * FROM facilities"
    ).fetchall()

    connection.close()

    return [dict(facility) for facility in facilities]
if __name__ == "__main__":
    create_tables()