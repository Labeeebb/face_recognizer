from celery import shared_task
from datetime import datetime, timedelta
from app.utils.database import get_db_session
from app.models.attendance import Attendance

@shared_task
def cleanup_old_attendance_records():
    """Cleanup attendance records older than 30 days."""
    db = get_db_session()
    try:
        cutoff_date = datetime.utcnow() - timedelta(days=30)
        db.query(Attendance).filter(Attendance.timestamp < cutoff_date).delete()
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()