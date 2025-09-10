from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class LeaveBase(BaseModel):
    user_id: int
    leave_type: str
    start_date: datetime
    end_date: datetime
    reason: str

class LeaveCreate(LeaveBase):
    pass

class LeaveUpdate(BaseModel):
    leave_type: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    reason: Optional[str] = None

class LeaveInDB(LeaveBase):
    id: int
    created_at: datetime
    updated_at: datetime

class Leave(LeaveInDB):
    pass