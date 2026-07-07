import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Union

logger = logging.getLogger(__name__)

class Storage:
    """Clase utilitaria para manejar la lectura y escritura segura de archivos JSON."""
    
    @staticmethod
    def load_json(file_path: Path, default: Union[Dict, List, None] = None) -> Any:
        if default is None:
            default = {}
        if not file_path.exists():
            logger.warning(f"Archivo no encontrado: {file_path}. Retornando valor por defecto.")
            return default
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            logger.error(f"Error decodificando JSON en {file_path}: {e}")
            return default
        except Exception as e:
            logger.error(f"Error inesperado leyendo {file_path}: {e}")
            return default

    @staticmethod
    def save_json(file_path: Path, data: Any) -> bool:
        try:
            file_path.parent.mkdir(parents=True, exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            logger.error(f"Error guardando JSON en {file_path}: {e}")
            return False