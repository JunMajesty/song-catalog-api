"""CRUD layer. Added server-side pagination and count()."""
from sqlalchemy import func, select
from app.api.models import SongSchema
from app.db import database, songs

async def post(payload: SongSchema):
    return await database.execute(songs.insert().values(name=payload.name, artist=payload.artist))

async def get(id: int):
    return await database.fetch_one(songs.select().where(id == songs.c.id))

async def get_all(limit: int = 100, offset: int = 0):
    q = songs.select().order_by(songs.c.created_date.desc(), songs.c.id.desc()).limit(limit).offset(offset)
    return await database.fetch_all(q)

async def count():
    return await database.fetch_one(select(func.count()).select_from(songs))

async def put(id: int, payload: SongSchema):
    q = songs.update().where(id == songs.c.id).values(name=payload.name, artist=payload.artist).returning(songs.c.id)
    return await database.execute(q)

async def delete(id: int):
    return await database.execute(songs.delete().where(id == songs.c.id))
