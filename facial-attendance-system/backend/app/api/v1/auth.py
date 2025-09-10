from fastapi import APIRouter, Depends, HTTPException
from app.schemas.auth import UserCreate, UserLogin, Token
from app.services.auth_service import AuthService
from app.core.security import create_access_token

router = APIRouter()
auth_service = AuthService()

@router.post("/login", response_model=Token)
async def login(user: UserLogin):
    user_data = await auth_service.authenticate_user(user.username, user.password)
    if not user_data:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/register", response_model=Token)
async def register(user: UserCreate):
    user_data = await auth_service.create_user(user)
    if not user_data:
        raise HTTPException(status_code=400, detail="User already exists")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}