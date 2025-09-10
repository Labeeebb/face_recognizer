from fastapi import APIRouter, Depends
from typing import List
from app.schemas.attendance import AttendanceReport
from app.services.report_service import ReportService

router = APIRouter()

@router.get("/attendance", response_model=List[AttendanceReport])
async def get_attendance_reports(
    start_date: str, 
    end_date: str, 
    report_service: ReportService = Depends()
):
    """
    Retrieve attendance reports for a specified date range.
    """
    reports = await report_service.get_attendance_reports(start_date, end_date)
    return reports

@router.get("/attendance/export")
async def export_attendance_reports(
    start_date: str, 
    end_date: str, 
    report_service: ReportService = Depends()
):
    """
    Export attendance reports for a specified date range.
    """
    file_path = await report_service.export_attendance_reports(start_date, end_date)
    return {"file_path": file_path}