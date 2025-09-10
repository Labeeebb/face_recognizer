from fastapi import APIRouter
from app.api.v1 import auth, users, attendance, reports, leave, admin, notifications, audit, geofence

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(users.router, prefix="/users", tags=["users"])
router.include_router(attendance.router, prefix="/attendance", tags=["attendance"])
router.include_router(reports.router, prefix="/reports", tags=["reports"])
router.include_router(leave.router, prefix="/leave", tags=["leave"])
router.include_router(admin.router, prefix="/admin", tags=["admin"])
router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
router.include_router(audit.router, prefix="/audit", tags=["audit"])
router.include_router(geofence.router, prefix="/geofence", tags=["geofence"])