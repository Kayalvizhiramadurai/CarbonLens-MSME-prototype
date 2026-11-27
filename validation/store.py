"""Module 2: save corrected / confirmed entries in SQLite."""
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parents[1] / "carbonlens.db"


def _conn():
    c = sqlite3.connect(DB)
    c.execute("""CREATE TABLE IF NOT EXISTS entries(
        id INTEGER PRIMARY KEY, month TEXT, source TEXT,
        quantity REAL, kgco2e REAL, confirmed INTEGER)""")
    return c


def validate(source: str, quantity: float) -> list[str]:
    errors = []
    if quantity is None or quantity <= 0:
        errors.append("Quantity must be positive")
    if not source:
        errors.append("Source is required")
    return errors


def save_entry(month, source, quantity, kgco2e):
    with _conn() as c:
        c.execute("INSERT INTO entries(month,source,quantity,kgco2e,confirmed) VALUES(?,?,?,?,1)",
                  (month, source, quantity, kgco2e))


def all_entries():
    import pandas as pd
    with _conn() as c:
        return pd.read_sql("SELECT * FROM entries", c)
