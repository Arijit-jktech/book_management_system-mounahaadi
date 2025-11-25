"""Utility script to create a user in the database.

Usage:
    python app/scripts/create_user.py username password [role]

This script uses the same async SQLAlchemy setup as the app.
"""
import sys
import asyncio
from app.db.session import async_session, engine
from app.db import models
from app.auth.auth import get_password_hash


async def create_user(username: str, password: str, role: str = "user"):
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
    async with async_session() as session:
        user = models.User(username=username, hashed_password=get_password_hash(password), role=role)
        session.add(user)
        await session.commit()
        print(f"Created user {username} with role {role}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python app/scripts/create_user.py username password [role]")
        sys.exit(1)
    username = sys.argv[1]
    password = sys.argv[2]
    role = sys.argv[3] if len(sys.argv) > 3 else "user"
    asyncio.run(create_user(username, password, role))
