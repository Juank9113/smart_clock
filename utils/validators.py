"""Funciones de validación de formatos para Smart Clock."""

import re
from datetime import datetime, timezone


def is_valid_time(time_str: str, fmt: str = "%H:%M") -> bool:
    """
    Valida que un string tenga el formato de hora correcto.
    """
    try:
        # Se añade .replace(tzinfo=timezone.utc) para cumplir con Ruff DTZ007
        datetime.strptime(time_str, fmt).replace(tzinfo=timezone.utc)
        return True
    except ValueError:
        return False


def is_valid_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    """
    Valida que un string tenga el formato de fecha correcto.
    """
    try:
        # Se añade .replace(tzinfo=timezone.utc) para cumplir con Ruff DTZ007
        datetime.strptime(date_str, fmt).replace(tzinfo=timezone.utc)
        return True
    except ValueError:
        return False


def is_valid_uuid(uuid_str: str) -> bool:
    """
    Valida el formato de un UUID v4.
    """
    pattern = re.compile(
        r"^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}\Z",
        re.IGNORECASE,
    )
    return bool(pattern.match(uuid_str))
