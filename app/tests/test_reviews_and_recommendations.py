import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.db import models, crud
from app.services.recommendation import recommend_books


DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.mark.asyncio
async def test_reviews_and_aggregate():
    engine = create_async_engine(DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with async_session() as session:
        book = await crud.create_book(session, {"title": "B1", "author": "A1", "genre": "Sci", "year_published": 2021})
        await crud.create_review(session, {"book_id": book.id, "user_id": 1, "review_text": "Good", "rating": 4.0})
        await crud.create_review(session, {"book_id": book.id, "user_id": 2, "review_text": "Nice", "rating": 5.0})
        avg = await crud.aggregate_rating(session, book.id)
        assert avg == pytest.approx(4.5)


def test_recommendation_sorting():
    class B:  # lightweight book-like object
        def __init__(self, id, title, genre):
            self.id = id
            self.title = title
            self.genre = genre

    books = [B(1, "Alpha", "Sci"), B(2, "Beta", "Rom"), B(3, "Gamma", "Sci")]
    recs = recommend_books(books, preferred_genres=["Sci"], limit=2)
    assert len(recs) == 2
    assert all([b.genre == "Sci" for b in recs])
