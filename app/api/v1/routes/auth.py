from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.helpers.auth import create_access_token
from app.helpers.security import hash_password, verify_password
from app.models.user import User
from app.schemas.auth import SignupRequest, UserAuth
from jose import jwt
router = APIRouter()


from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException


@router.post("/signup")
async def signup(request: SignupRequest, db: AsyncSession = Depends(get_db)):

    result = await db.execute(
        select(User).where(User.email == request.email)
    )
    existing_user = result.scalars().first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")

    new_user = User(
        email=request.email,
        hashed_password=hash_password(request.password),
        is_active=request.is_active,
        full_name=request.full_name,
        
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    token = create_access_token({"sub": new_user.email})

    return {
        "message": "User register succesfully"
    }
    
    
@router.post("/login")
async def login(request: SignupRequest, db: AsyncSession = Depends(get_db)):

    result = await db.execute(
        select(User).where(User.email == request.email)
    )
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if not verify_password(request.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_access_token({"sub": user.email})

    return {
        "message": "User login succesfully",
        "access_token": token,
        "token_type": "bearer"
    }