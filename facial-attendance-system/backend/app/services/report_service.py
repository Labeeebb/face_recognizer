from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models import Attendance
from app.schemas import Attendance as AttendanceSchema
from app.utils.database import get_db

router = APIRouter()

@router.get("/attendance/reports", response_model=list[AttendanceSchema])
def get_attendance_reports(db: Session = Depends(get_db)):
    """
    Retrieve attendance reports from the database.
    """
    reports = db.query(Attendance).all()
    return reports

@router.get("/attendance/reports/{user_id}", response_model=list[AttendanceSchema])
def get_user_attendance_reports(user_id: int, db: Session = Depends(get_db)):
    """
    Retrieve attendance reports for a specific user.
    """
    reports = db.query(Attendance).filter(Attendance.user_id == user_id).all()
    return reports

@router.post("/attendance/reports", response_model=AttendanceSchema)
def create_attendance_report(report: AttendanceSchema, db: Session = Depends(get_db)):
    """
    Create a new attendance report.
    """
    db.add(report)
    db.commit()
    db.refresh(report)
    return report

@router.delete("/attendance/reports/{report_id}")
def delete_attendance_report(report_id: int, db: Session = Depends(get_db)):
    """
    Delete an attendance report by ID.
    """
    report = db.query(Attendance).filter(Attendance.id == report_id).first()
    if report:
        db.delete(report)
        db.commit()
        return {"message": "Report deleted successfully"}
    return {"message": "Report not found"}