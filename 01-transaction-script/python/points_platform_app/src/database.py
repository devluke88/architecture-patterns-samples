"""SQLite connection"""

import sqlite3
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "points.db"


@contextmanager
def transaction() -> Generator[sqlite3.Connection]:
    """Commit on success, roll back on any exception."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            conn.execute("BEGIN IMMEDIATE")
            yield conn
    finally:
        conn.close()


def get_db() -> Generator[sqlite3.Connection]:
    """FastAPI dependency: one connection per request. Actions commit or roll back."""
    # FastAPI may open, use and close the connection in different worker threads.
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()
