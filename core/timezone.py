"""
Utilidades de zona horaria para Argentina (UTC-3)
"""
from datetime import datetime, timezone, timedelta


def get_argentina_time():
    """
    Retorna la fecha y hora actual en zona horaria de Argentina (UTC-3).
    Útil para usar como default en columnas DateTime de SQLAlchemy.
    
    Returns:
        datetime: Datetime con timezone UTC-3 (Argentina)
    """
    argentina_tz = timezone(timedelta(hours=-3))
    return datetime.now(argentina_tz)
