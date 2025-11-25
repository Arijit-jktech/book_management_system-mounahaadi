from typing import List
from app.db import models


def recommend_books(all_books: List[models.Book], preferred_genres: List[str] = None, limit: int = 10):
    preferred_genres = preferred_genres or []

    def score(book: models.Book):
        return (1 if (book.genre and book.genre in preferred_genres) else 0, book.title)

    sorted_books = sorted(all_books, key=score, reverse=True)
    return sorted_books[:limit]
