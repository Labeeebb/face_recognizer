from fastapi import APIRouter, BackgroundTasks
from pydantic import BaseModel
from typing import List

router = APIRouter()

class Notification(BaseModel):
    user_id: int
    message: str

@router.post("/notifications/send", response_model=Notification)
async def send_notification(notification: Notification, background_tasks: BackgroundTasks):
    background_tasks.add_task(deliver_notification, notification)
    return notification

def deliver_notification(notification: Notification):
    # Logic to send notification (e.g., email, SMS, push notification)
    print(f"Sending notification to user {notification.user_id}: {notification.message}")

@router.get("/notifications", response_model=List[Notification])
async def get_notifications():
    # Logic to retrieve notifications
    return []  # Placeholder for actual notification retrieval logic