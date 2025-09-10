from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceResponse
from app.services.attendance_service import AttendanceService
from app.core.dependencies import get_db

router = APIRouter()

@router.post("/", response_model=AttendanceResponse)
def create_attendance(attendance: AttendanceCreate, db: Session = Depends(get_db)):
    db_attendance = AttendanceService.create_attendance(db=db, attendance=attendance)
    if not db_attendance:
        raise HTTPException(status_code=400, detail="Attendance could not be created")
    return db_attendance

@router.get("/{attendance_id}", response_model=AttendanceResponse)
def read_attendance(attendance_id: int, db: Session = Depends(get_db)):
    db_attendance = AttendanceService.get_attendance(db=db, attendance_id=attendance_id)
    if db_attendance is None:
        raise HTTPException(status_code=404, detail="Attendance not found")
    return db_attendance

@router.get("/", response_model=list[AttendanceResponse])
def read_attendance_list(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    attendances = AttendanceService.get_attendance_list(db=db, skip=skip, limit=limit)
    return attendances