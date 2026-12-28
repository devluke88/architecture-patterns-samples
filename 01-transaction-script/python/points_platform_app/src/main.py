import sqlite3
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI

from src.bootstrap import bootstrap
from src.database import get_db
from src.actions import (
    AccountRequest,
    CreditRequest,
    DebitRequest,
    create_account,
    credit_points,
    debit_points,
    get_account,
)

Db = Annotated[sqlite3.Connection, Depends(get_db)]


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    # Runs once on startup: creates the schema and loads dummy data
    bootstrap()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/v1/accounts/", status_code=201)
def create_account_endpoint(request: AccountRequest, db: Db):
    return create_account(request, db)


@app.get("/v1/accounts/{account_id}")
def get_account_endpoint(account_id: str, db: Db):
    return get_account(account_id, db)


@app.post("/v1/accounts/{account_id}/points/credit")
def credit_points_endpoint(account_id: str, request: CreditRequest, db: Db):
    return credit_points(account_id, request, db)


@app.post("/v1/accounts/{account_id}/points/debit")
def debit_points_endpoint(account_id: str, request: DebitRequest, db: Db):
    return debit_points(account_id, request, db)
