from celery import shared_task
from backend.app.services.report_service import ReportService

@shared_task
def generate_attendance_report(start_date, end_date):
    report_service = ReportService()
    report = report_service.create_attendance_report(start_date, end_date)
    return report

@shared_task
def generate_leave_report(start_date, end_date):
    report_service = ReportService()
    report = report_service.create_leave_report(start_date, end_date)
    return report

@shared_task
def generate_user_activity_report(user_id):
    report_service = ReportService()
    report = report_service.create_user_activity_report(user_id)
    return report