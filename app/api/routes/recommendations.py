from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_session
from app.db import crud
from app.services.recommendation import recommend_books

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/")
async def get_recommendations(genres: List[str] = [], limit: int = 10, db: AsyncSession = Depends(get_session)):
    books = await crud.list_books(db, limit=1000)
    recs = recommend_books(books, preferred_genres=genres, limit=limit)
    return [ {"id": b.id, "title": b.title, "author": b.author, "genre": b.genre} for b in recs ]
