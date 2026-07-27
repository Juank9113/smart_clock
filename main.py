import logging
import sys

from PyQt6.QtWidgets import QApplication

from config.paths import STYLES_DIR
from ui.main_window import MainWindow
from utils.helpers import setup_logging

logger = logging.getLogger(__name__)


def main():
    """Punto de entrada principal de la aplicación."""
    setup_logging()

    app = QApplication(sys.argv)

    # Cargar estilos globales si existen
    style_file = STYLES_DIR / "main.qss"
    if style_file.exists():
        try:
            with open(style_file, "r", encoding="utf-8") as f:
                app.setStyleSheet(f.read())
            logger.info("Estilos cargados correctamente.")
        except (OSError, UnicodeDecodeError) as e:
            logger.error(f"Error cargando estilos: {e}")
    else:
        logger.warning("Archivo de estilos no encontrado. Usando tema por defecto.")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
