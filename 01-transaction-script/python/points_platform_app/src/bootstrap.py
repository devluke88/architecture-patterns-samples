"""Create the database schema and load dummy data"""

from src.database import transaction

# Timestamps are stored as ISO 8601 text in UTC.
SCHEMA = """
CREATE TABLE IF NOT EXISTS accounts (
    id         TEXT PRIMARY KEY,
    name       TEXT NOT NULL,
    balance    INTEGER NOT NULL DEFAULT 0 CHECK (balance >= 0),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
)
"""

DUMMY_ACCOUNTS = [
    ("acc_06a3424409824b738ce31b819865daf6", "Test Account 1", 120, "2026-12-01T09:00:00+00:00", "2026-12-05T14:30:00+00:00"),
    ("acc_511aa6a794574aa8b7a9da931c57b5c9", "Test Account 2", 450, "2026-12-02T10:15:00+00:00", "2026-12-10T08:45:00+00:00"),
    ("acc_136ad065adbd460e859d8ce3e9499d2a", "Test Account 3", 0, "2026-12-03T11:20:00+00:00", "2026-12-03T11:20:00+00:00"),
]


def bootstrap() -> None:
    """Safe to run on every start: dummy data is only added to an empty table."""
    with transaction() as conn:
        conn.execute(SCHEMA)
        if conn.execute("SELECT 1 FROM accounts LIMIT 1").fetchone() is None:
            conn.executemany(
                "INSERT INTO accounts (id, name, balance, created_at, updated_at)"
                " VALUES (?, ?, ?, ?, ?)",
                DUMMY_ACCOUNTS,
            )
