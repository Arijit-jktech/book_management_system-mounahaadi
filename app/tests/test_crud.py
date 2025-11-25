import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.db import models, crud


DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.mark.asyncio
async def test_create_and_get_book():
    engine = create_async_engine(DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with async_session() as session:
        book = await crud.create_book(session, {"title": "A", "author": "Author", "genre": "F", "year_published": 2020})
        assert book.id is not None
        fetched = await crud.get_book(session, book.id)
        assert fetched.title == "A"
