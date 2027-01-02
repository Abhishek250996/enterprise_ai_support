
import sqlite3
import pandas as pd
from pathlib import Path


# Keep database in the same folder as database.py
DB_PATH = Path(__file__).resolve().parent / "support.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Create table if it does not exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_ticket TEXT NOT NULL,
            status TEXT DEFAULT 'Open'
        )
    """)

    # Check existing columns
    cursor.execute("PRAGMA table_info(tickets)")
    existing_columns = [
        column[1] for column in cursor.fetchall()
    ]

    # Add missing columns safely
    new_columns = {
        "category": "TEXT",
        "priority": "TEXT",
        "resolution_hours": "REAL"
    }

    for column_name, data_type in new_columns.items():

        if column_name not in existing_columns:
            cursor.execute(
                f"ALTER TABLE tickets ADD COLUMN {column_name} {data_type}"
            )

    connection.commit()
    connection.close()

    print("Database and table created successfully!")


def insert_db(
    customer_ticket,
    status="Open",
    category=None,
    priority=None,
    resolution_hours=None
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tickets (
            customer_ticket,
            status,
            category,
            priority,
            resolution_hours
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        customer_ticket,
        status,
        category,
        priority,
        resolution_hours
    ))

    connection.commit()

    ticket_id = cursor.lastrowid

    connection.close()

    return ticket_id


def get_all_tickets():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tickets")

    results = cursor.fetchall()

    connection.close()

    return results


def load_tickets_from_database():

    connection = get_connection()

    query = "SELECT * FROM tickets"

    df = pd.read_sql_query(query, connection)

    connection.close()

    return df


if __name__ == "__main__":

    create_database()

    results = get_all_tickets()

    for ticket in results:
        print(ticket)

    tickets_df = load_tickets_from_database()

    print("\n===== ACTUAL DATABASE TICKETS =====")
    print(tickets_df)

    print("\n===== DATABASE TICKET STATUS =====")
    print(tickets_df["status"].value_counts())
