"""Create Account action"""

import sqlite3
from datetime import UTC, datetime
from uuid import uuid4

from pydantic import BaseModel


class AccountRequest(BaseModel):
    name: str


def create_account(request: AccountRequest, db: sqlite3.Connection) -> dict:
    now = datetime.now(UTC).isoformat(timespec="seconds")
    account = {
        "id": f"acc_{uuid4().hex}",
        "name": request.name,
        "balance": 0,
        "created_at": now,
        "updated_at": now,
    }

    try:
        db.execute(
            """
            INSERT INTO accounts (id, name, balance, created_at, updated_at)
            VALUES (:id, :name, :balance, :created_at, :updated_at)
            """,
            account,
        )
        db.commit()
    except Exception:
        db.rollback()
        raise

    return account
