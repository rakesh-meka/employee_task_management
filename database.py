import sqlite3


def connect_db():

    conn = sqlite3.connect("company.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        department TEXT NOT NULL

    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        title TEXT NOT NULL,

        status TEXT NOT NULL,

        employee_id INTEGER,

        FOREIGN KEY(employee_id)
        REFERENCES employees(id)

    )
    """)

    conn.commit()

    return conn