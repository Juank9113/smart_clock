"""Módulo para manejo de persistencia de datos en formato JSON."""

import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class Storage:
    """Clase estática para operaciones de lectura y escritura de archivos JSON."""

    @staticmethod
    def load_json(file_path: Path, default: Any = None) -> Any:
        """
        Carga datos desde un archivo JSON de forma segura.

        Args:
            file_path: Ruta al archivo JSON.
            default: Valor por defecto si el archivo no existe o está vacío.

        Returns:
            Los datos cargados o el valor por defecto.
        """
        if not file_path.exists():
            logger.info(f"Archivo no encontrado, usando valor por defecto: {file_path}")
            return default if default is not None else []

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return default if default is not None else []
                return json.loads(content)
        except (OSError, json.JSONDecodeError) as e:
            # Capturamos solo errores de disco o de formato JSON (evita Ruff BLE001)
            logger.error(f"Error leyendo el archivo {file_path}: {e}")
            return default if default is not None else []

    @staticmethod
    def save_json(file_path: Path, data: Any) -> None:
        """
        Guarda datos en un archivo JSON de forma segura.

        Args:
            file_path: Ruta al archivo JSON.
            data: Datos a guardar (debe ser serializable a JSON).
        """
        try:
            # Asegurar que el directorio padre existe (evita errores si la carpeta data/ no existe)
            file_path.parent.mkdir(parents=True, exist_ok=True)

            with open(file_path, "w", encoding="utf-8") as f:
                # ensure_ascii=False permite guardar emojis en las etiquetas sin escapar
                json.dump(data, f, indent=4, ensure_ascii=False)
        except OSError as e:
            logger.error(f"Error guardando el archivo {file_path}: {e}")
