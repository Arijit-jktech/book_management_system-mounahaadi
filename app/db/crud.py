from typing import List, Optional
from sqlalchemy import select, update, delete, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import models


async def create_book(db: AsyncSession, book_data: dict) -> models.Book:
    book = models.Book(**book_data)
    db.add(book)
    await db.commit()
    await db.refresh(book)
    return book


async def get_book(db: AsyncSession, book_id: int) -> Optional[models.Book]:
    result = await db.execute(select(models.Book).where(models.Book.id == book_id))
    return result.scalars().first()


async def list_books(db: AsyncSession, limit: int = 100) -> List[models.Book]:
    result = await db.execute(select(models.Book).limit(limit))
    return result.scalars().all()


async def update_book(db: AsyncSession, book_id: int, data: dict) -> Optional[models.Book]:
    await db.execute(update(models.Book).where(models.Book.id == book_id).values(**data))
    await db.commit()
    return await get_book(db, book_id)


async def delete_book(db: AsyncSession, book_id: int) -> None:
    await db.execute(delete(models.Book).where(models.Book.id == book_id))
    await db.commit()


async def create_review(db: AsyncSession, review_data: dict) -> models.Review:
    rev = models.Review(**review_data)
    db.add(rev)
    await db.commit()
    await db.refresh(rev)
    return rev


async def list_reviews_for_book(db: AsyncSession, book_id: int) -> List[models.Review]:
    result = await db.execute(select(models.Review).where(models.Review.book_id == book_id))
    return result.scalars().all()


async def aggregate_rating(db: AsyncSession, book_id: int) -> Optional[float]:
    result = await db.execute(select(func.avg(models.Review.rating)).where(models.Review.book_id == book_id))
    avg_rating = result.scalar()
    return float(avg_rating) if avg_rating is not None else None
