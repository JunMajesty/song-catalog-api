"""Schemas forked from https://github.com/testdrivenio/fastapi-sqlmodel-alembic."""
from datetime import datetime
from pydantic import BaseModel, Field

class SongSchema(BaseModel):
    name: str = Field(..., max_length=255)
    artist: str = Field(..., max_length=255)

class SongDB(SongSchema):
    id: int
    created_date: datetime | None = None
