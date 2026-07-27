"""Funciones de formato para mejorar la legibilidad en la UI."""


def format_alarm_time(time_str: str) -> str:
    """
    Convierte una hora en formato 24 horas ('HH:MM') a formato 12 horas con AM/PM.

    Args:
        time_str: Cadena de texto con la hora (ej. '14:30').

    Returns:
        str: Hora formateada (ej. '02:30 PM'). Si hay error, devuelve el texto original.
    """
    try:
        hour, minute = map(int, time_str.split(":"))
        period = "AM" if hour < 12 else "PM"
        display_hour = hour % 12
        if display_hour == 0:
            display_hour = 12
        return f"{display_hour:02d}:{minute:02d} {period}"
    except (ValueError, AttributeError):
        # Si el string no tiene el formato esperado, lo devuelve tal cual para evitar crashes
        return str(time_str)
