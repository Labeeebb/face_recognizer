from celery import shared_task
from backend.app.services.notification_service import NotificationService

@shared_task
def send_notification_task(user_id, message):
    notification_service = NotificationService()
    notification_service.send_notification(user_id, message)