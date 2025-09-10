from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.auth_service import AuthService
from app.services.user_service import UserService
from app.services.attendance_service import AttendanceService
from app.services.geolocation_service import GeolocationService
from app.services.notification_service import NotificationService

def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(db)

def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)

def get_attendance_service(db: Session = Depends(get_db)) -> AttendanceService:
    return AttendanceService(db)

def get_geolocation_service(db: Session = Depends(get_db)) -> GeolocationService:
    return GeolocationService(db)

def get_notification_service(db: Session = Depends(get_db)) -> NotificationService:
    return NotificationService(db)