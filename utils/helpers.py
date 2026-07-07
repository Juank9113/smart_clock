import logging
import sys

def setup_logging(level: int = logging.INFO):
    """Configura el sistema de logs global de la aplicación."""
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )