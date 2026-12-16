"""DB layer forked from https://github.com/testdrivenio/fastapi-sqlmodel-alembic.

Upstream author: testdriven.io. License: MIT (see LICENSE).
Upstream used PostgreSQL via SQLModel + Alembic migrations; this fork uses
SQLite + aiosqlite so it runs locally with no external dependencies.
"""
import os
from databases import Database
from sqlalchemy import Column, DateTime, Index, Integer, MetaData, String, Table, create_engine, func

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
database = Database(DATABASE_URL)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
metadata = MetaData()

songs = Table(
    "songs", metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(255), nullable=False),
    Column("artist", String(255), nullable=False),
    Column("created_date", DateTime, default=func.now(), nullable=False),
    Index("ix_songs_created_date", "created_date"),
)
