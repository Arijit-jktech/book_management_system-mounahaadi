from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_session
from app.auth.auth import verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/token")
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_session)):
    result = await db.execute("SELECT id, username, hashed_password, role FROM users WHERE username = :username", {"username": form_data.username})
    row = result.first()
    if not row:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    user_id, username, hashed_pw, role = row
    if not verify_password(form_data.password, hashed_pw):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    access_token_expires = timedelta(minutes=60*24)
    token = create_access_token({"sub": username}, expires_delta=access_token_expires)
    return {"access_token": token, "token_type": "bearer"}
