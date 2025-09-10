from pydantic import BaseModel
from datetime import datetime

class AuditLog(BaseModel):
    id: int
    user_id: int
    action: str
    timestamp: datetime
    details: str

    class Config:
        orm_mode = True