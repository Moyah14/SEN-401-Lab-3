"""
Module: models.py
Purpose: SQLite data layer — migrates Lab 3 inventory.py seed data into a database.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

from inventory import inventory

DB_DIR = Path(__file__).resolve().parent / "database"
DB_PATH = DB_DIR / "inventory.db"


def get_connection() -> sqlite3.Connection:
    """Return a SQLite connection with Row factory enabled."""
    DB_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the inventory table if it does not already exist."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_name TEXT NOT NULL UNIQUE,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            )
            """
        )
        conn.commit()


def migrate_from_inventory_module() -> None:
    """Seed or update SQLite rows from the Lab 3 inventory.py list."""
    init_db()
    with get_connection() as conn:
        for item in inventory:
            conn.execute(
                """
                INSERT INTO inventory (item_name, quantity, price)
                VALUES (?, ?, ?)
                ON CONFLICT(item_name) DO UPDATE SET
                    quantity = excluded.quantity,
                    price = excluded.price
                """,
                (
                    item["item_name"],
                    int(item["quantity"]),
                    float(item["price"]),
                ),
            )
        conn.commit()


def fetch_all_items() -> list[dict]:
    """Load all inventory rows as dictionaries for controllers and utils."""
    init_db()
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT item_name, quantity, price FROM inventory ORDER BY item_name"
        ).fetchall()
    return [
        {
            "item_name": row["item_name"],
            "quantity": int(row["quantity"]),
            "price": float(row["price"]),
        }
        for row in rows
    ]
