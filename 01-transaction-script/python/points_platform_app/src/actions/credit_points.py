"""Credit Points action"""

import sqlite3
from datetime import UTC, datetime

from fastapi import HTTPException
from pydantic import BaseModel, PositiveInt


class CreditRequest(BaseModel):
    points: PositiveInt


def credit_points(
    account_id: str, request: CreditRequest, db: sqlite3.Connection
) -> dict:
    try:
        # Lock before reading, so the balance can't change between the read and the update.
        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            "SELECT balance FROM accounts WHERE id = ?", (account_id,)
        ).fetchone()

        if row is None:
            raise HTTPException(status_code=404, detail="Account not found")

        balance = row["balance"] + request.points
        updated_at = datetime.now(UTC).isoformat(timespec="seconds")
        db.execute(
            "UPDATE accounts SET balance = ?, updated_at = ? WHERE id = ?",
            (balance, updated_at, account_id),
        )
        db.commit()
    except Exception:
        db.rollback()
        raise

    return {"account_id": account_id, "balance": balance}
