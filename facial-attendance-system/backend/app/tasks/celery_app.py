from celery import Celery
import os

# Create a new Celery instance
celery_app = Celery(
    'facial_attendance_system',
    broker=os.getenv('CELERY_BROKER_URL'),
    backend=os.getenv('CELERY_RESULT_BACKEND')
)

# Load task modules from all registered Django app configs.
celery_app.autodiscover_tasks()