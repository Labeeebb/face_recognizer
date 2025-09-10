from sqlalchemy.orm import Session
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate
from app.utils.time_utils import get_current_time

class AttendanceService:
    def __init__(self, db: Session):
        self.db = db

    def create_attendance(self, attendance_data: AttendanceCreate) -> Attendance:
        attendance = Attendance(**attendance_data.dict(), timestamp=get_current_time())
        self.db.add(attendance)
        self.db.commit()
        self.db.refresh(attendance)
        return attendance

    def get_attendance(self, attendance_id: int) -> Attendance:
        return self.db.query(Attendance).filter(Attendance.id == attendance_id).first()

    def update_attendance(self, attendance_id: int, attendance_data: AttendanceUpdate) -> Attendance:
        attendance = self.get_attendance(attendance_id)
        if attendance:
            for key, value in attendance_data.dict(exclude_unset=True).items():
                setattr(attendance, key, value)
            self.db.commit()
            self.db.refresh(attendance)
        return attendance

    def delete_attendance(self, attendance_id: int) -> bool:
        attendance = self.get_attendance(attendance_id)
        if attendance:
            self.db.delete(attendance)
            self.db.commit()
            return True
        return False

    def get_all_attendance(self):
        return self.db.query(Attendance).all()