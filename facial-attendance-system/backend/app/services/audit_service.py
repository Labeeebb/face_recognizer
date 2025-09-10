from sqlalchemy.orm import Session
from app.models.audit_log import AuditLog
from app.schemas.audit import AuditCreate
from datetime import datetime

class AuditService:
    def __init__(self, db: Session):
        self.db = db

    def create_audit_log(self, audit: AuditCreate):
        db_audit_log = AuditLog(
            action=audit.action,
            user_id=audit.user_id,
            timestamp=datetime.utcnow(),
            details=audit.details
        )
        self.db.add(db_audit_log)
        self.db.commit()
        self.db.refresh(db_audit_log)
        return db_audit_log

    def get_audit_logs(self, skip: int = 0, limit: int = 100):
        return self.db.query(AuditLog).offset(skip).limit(limit).all()