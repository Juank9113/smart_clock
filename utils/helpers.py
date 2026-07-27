"""Funciones auxiliares y configuración global para Smart Clock."""

import logging
import sys


def setup_logging(level: int = logging.INFO) -> None:
    """
    Configura el sistema de logs global de la aplicación.

    Args:
        level: Nivel de logging (por defecto logging.INFO).
    """
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )
