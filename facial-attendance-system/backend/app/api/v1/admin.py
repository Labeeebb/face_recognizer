from fastapi import APIRouter, Depends
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.services.user_service import UserService
from app.core.dependencies import get_current_active_user, get_user_service

router = APIRouter()

@router.post("/users/", response_model=UserResponse)
async def create_user(user: UserCreate, user_service: UserService = Depends(get_user_service)):
    return await user_service.create_user(user)

@router.get("/users/{user_id}", response_model=UserResponse)
async def read_user(user_id: int, user_service: UserService = Depends(get_user_service)):
    return await user_service.get_user(user_id)

@router.put("/users/{user_id}", response_model=UserResponse)
async def update_user(user_id: int, user: UserUpdate, user_service: UserService = Depends(get_user_service)):
    return await user_service.update_user(user_id, user)

@router.delete("/users/{user_id}", response_model=dict)
async def delete_user(user_id: int, user_service: UserService = Depends(get_user_service)):
    await user_service.delete_user(user_id)
    return {"message": "User deleted successfully."}