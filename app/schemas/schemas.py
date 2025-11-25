from typing import Optional, List
from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    username: str
    password: str
    role: Optional[str] = "user"


class UserRead(BaseModel):
    id: int
    username: str
    role: str

    class Config:
        orm_mode = True


class BookCreate(BaseModel):
    title: str
    author: str
    genre: Optional[str]
    year_published: Optional[int]
    summary: Optional[str]


class BookRead(BaseModel):
    id: int
    title: str
    author: str
    genre: Optional[str]
    year_published: Optional[int]
    summary: Optional[str]

    class Config:
        orm_mode = True


class ReviewCreate(BaseModel):
    user_id: int
    review_text: str
    rating: float = Field(..., ge=0.0, le=5.0)


class ReviewRead(BaseModel):
    id: int
    user_id: int
    review_text: str
    rating: float

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
