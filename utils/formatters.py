from datetime import datetime

def format_time(dt: datetime | None = None, fmt: str = "%H:%M:%S") -> str:
    """
    Formatea un objeto datetime a string. 
    Si no se pasa nada (o se pasa None), usa la hora actual.
    """
    if dt is None:
        dt = datetime.now()
    return dt.strftime(fmt)

def format_date(dt: datetime | None = None, fmt: str = "%A, %d %B %Y") -> str:
    """
    Formatea un objeto datetime a string de fecha. 
    Si no se pasa nada (o se pasa None), usa la fecha actual.
    """
    if dt is None:
        dt = datetime.now()
    return dt.strftime(fmt)

def format_alarm_time(time_str: str) -> str:
    """
    Convierte formato 24h ('14:30') a formato 12h ('02:30 PM').
    Si el formato es inválido, retorna el string original.
    """
    try:
        dt = datetime.strptime(time_str, "%H:%M")
        return dt.strftime("%I:%M %p")
    except ValueError:
        return time_str