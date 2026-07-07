import sys
import logging
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from ui.main_window import MainWindow
from utils.helpers import setup_logging
from config.paths import STYLES_DIR

logger = logging.getLogger(__name__)

def main():
    """Punto de entrada principal de la aplicación Smart Clock."""
    # Configurar logging
    setup_logging(level=logging.INFO)
    logger.info("Iniciando Smart Clock...")
    
    # Crear aplicación Qt
    app = QApplication(sys.argv)
    app.setApplicationName("Smart Clock")
    app.setApplicationVersion("1.0.0")
    
    # Cargar estilos globales
    style_file = STYLES_DIR / "default.qss"
    if style_file.exists():
        try:
            with open(style_file, 'r', encoding='utf-8') as f:
                app.setStyleSheet(f.read())
            logger.info("Estilos cargados correctamente.")
        except Exception as e:
            logger.error(f"Error cargando estilos: {e}")
    else:
        logger.warning(f"Archivo de estilos no encontrado: {style_file}")
    
    # Crear y mostrar ventana principal
    try:
        window = MainWindow()
        window.show()
        logger.info("Ventana principal mostrada. Aplicación lista.")
        
        # Ejecutar loop de eventos
        sys.exit(app.exec())
    except Exception as e:
        logger.critical(f"Error fatal en la aplicación: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()