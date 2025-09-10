from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AttendanceBase(BaseModel):
    user_id: int
    timestamp: datetime
    status: str  # e.g., "present", "absent", "late"

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceUpdate(BaseModel):
    status: Optional[str] = None

class Attendance(AttendanceBase):
    id: int

    class Config:
        orm_mode = True