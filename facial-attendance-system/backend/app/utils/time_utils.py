from datetime import datetime
import pytz

def get_current_time(timezone: str) -> str:
    """Get the current time in the specified timezone."""
    tz = pytz.timezone(timezone)
    return datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S')

def convert_to_utc(local_time: str, timezone: str) -> str:
    """Convert local time to UTC."""
    local_tz = pytz.timezone(timezone)
    local_dt = local_tz.localize(datetime.strptime(local_time, '%Y-%m-%d %H:%M:%S'))
    utc_dt = local_dt.astimezone(pytz.utc)
    return utc_dt.strftime('%Y-%m-%d %H:%M:%S')

def format_timestamp(timestamp: float) -> str:
    """Format a Unix timestamp into a readable string."""
    return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')