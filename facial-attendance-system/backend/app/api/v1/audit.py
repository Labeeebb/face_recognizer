from fastapi import APIRouter, Depends
from app.schemas.audit import AuditLogCreate, AuditLogResponse
from app.services.audit_service import AuditService
from app.core.dependencies import get_current_user

router = APIRouter()

@router.post("/logs/", response_model=AuditLogResponse)
async def create_audit_log(log: AuditLogCreate, current_user: str = Depends(get_current_user)):
    return await AuditService.create_audit_log(log, current_user)

@router.get("/logs/", response_model=list[AuditLogResponse])
async def get_audit_logs(current_user: str = Depends(get_current_user)):
    return await AuditService.get_audit_logs(current_user)