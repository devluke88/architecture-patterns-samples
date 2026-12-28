"""Get Account action"""

import sqlite3

from fastapi import HTTPException


def get_account(account_id: str, db: sqlite3.Connection) -> dict:
    row = db.execute(
        """
        SELECT id, name, balance, created_at, updated_at
        FROM accounts
        WHERE id = ?
        """,
        (account_id,),
    ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Account not found")

    return dict(row)
