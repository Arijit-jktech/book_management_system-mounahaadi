from fastapi import FastAPI
from app.api.routes import books, recommendations, auth
from app.db import models
from app.db.session import engine

app = FastAPI(title="Book Management System")

app.include_router(auth.router)
app.include_router(books.router)
app.include_router(recommendations.router)


@app.on_event("startup")
async def startup():
    # create tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)


@app.get("/health")
async def health():
    return {"status": "ok"}
