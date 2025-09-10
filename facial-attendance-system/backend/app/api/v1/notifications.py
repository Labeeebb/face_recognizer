from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.services.notification_service import NotificationService

router = APIRouter()
notification_service = NotificationService()

@router.post("/", response_model=NotificationResponse)
async def create_notification(notification: NotificationCreate):
    try:
        return await notification_service.create_notification(notification)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[NotificationResponse])
async def get_notifications():
    try:
        return await notification_service.get_all_notifications()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))