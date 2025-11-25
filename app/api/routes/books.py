from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.schemas.schemas import BookCreate, BookRead, ReviewCreate, ReviewRead
from app.db.session import get_session
from app.db import crud
from app.auth.auth import get_current_user
from app.services.llama_client import LlamaClient

router = APIRouter(prefix="/books", tags=["books"])

llama = LlamaClient()


@router.post("/", response_model=BookRead)
async def create_book(book: BookCreate, db: AsyncSession = Depends(get_session), user=Depends(get_current_user)):
    book_obj = await crud.create_book(db, book.dict())
    return book_obj


@router.get("/", response_model=List[BookRead])
async def list_books(db: AsyncSession = Depends(get_session)):
    return await crud.list_books(db)


@router.get("/{book_id}", response_model=BookRead)
async def get_book(book_id: int, db: AsyncSession = Depends(get_session)):
    book = await crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.put("/{book_id}", response_model=BookRead)
async def update_book(book_id: int, data: BookCreate, db: AsyncSession = Depends(get_session), user=Depends(get_current_user)):
    book = await crud.update_book(db, book_id, data.dict())
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.delete("/{book_id}")
async def delete_book(book_id: int, db: AsyncSession = Depends(get_session), user=Depends(get_current_user)):
    await crud.delete_book(db, book_id)
    return {"ok": True}


@router.post("/{book_id}/reviews", response_model=ReviewRead)
async def add_review(book_id: int, review: ReviewCreate, db: AsyncSession = Depends(get_session), user=Depends(get_current_user)):
    book = await crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    data = review.dict()
    data["book_id"] = book_id
    rev = await crud.create_review(db, data)
    return rev


@router.get("/{book_id}/reviews", response_model=List[ReviewRead])
async def get_reviews(book_id: int, db: AsyncSession = Depends(get_session)):
    return await crud.list_reviews_for_book(db, book_id)


@router.get("/{book_id}/summary")
async def get_book_summary(book_id: int, db: AsyncSession = Depends(get_session)):
    book = await crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    rating = await crud.aggregate_rating(db, book_id)
    summary = book.summary or llama.generate_summary(f"{book.title} by {book.author}.\n{book.summary or ''}")
    return {"book": BookRead.from_orm(book), "summary": summary, "avg_rating": rating}


@router.post("/generate-summary")
async def generate_summary(payload: dict):
    text = payload.get("text")
    if not text:
        raise HTTPException(status_code=400, detail="Missing text for summary")
    s = llama.generate_summary(text)
    return {"summary": s}
