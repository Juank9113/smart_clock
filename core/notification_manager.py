import logging
from PyQt6.QtWidgets import QMessageBox, QWidget
from PyQt6.QtGui import QIcon, QSystemTrayIcon
from PyQt6.QtCore import QObject
from config.paths import ICONS_DIR

logger = logging.getLogger(__name__)

class NotificationManager(QObject):
    """
    Sistema centralizado para mostrar notificaciones al usuario.
    Se tipa explícitamente para aceptar solo QWidget como padre visual.
    """
    
    def __init__(self, parent: QWidget | None = None):
        # Pasamos el padre al constructor de QObject
        super().__init__(parent)
        
        # Guardamos el padre explícitamente como QWidget para evitar errores de Pylance
        self._parent_widget = parent 
        self.tray_icon = None
        
        self._setup_tray()

    def _setup_tray(self):
        """Configura el icono en la bandeja del sistema (tray) si existe el asset."""
        icon_path = ICONS_DIR / "app_icon.png"
        if icon_path.exists():
            self.tray_icon = QSystemTrayIcon(QIcon(str(icon_path)), self._parent_widget)
            self.tray_icon.setToolTip("Smart Clock")
            # self.tray_icon.show() # Descomenta si quieres el icono en la bandeja del sistema

    def show_popup(self, title: str, message: str):
        """Muestra un cuadro de diálogo modal centrado en el padre."""
        logger.info(f"Popup mostrado: {title} - {message}")
        
        # Usamos self._parent_widget que ya está tipado correctamente como QWidget
        msg = QMessageBox(self._parent_widget)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg.exec()

    def show_tray_notification(self, title: str, message: str):
        """Muestra una notificación del sistema (toaster) si es posible, si no, usa popup."""
        if self.tray_icon and self.tray_icon.isVisible():
            self.tray_icon.showMessage(
                title, 
                message, 
                QSystemTrayIcon.MessageIcon.Information, 
                5000 # Duración en milisegundos
            )
        else:
            # Fallback a popup modal si no hay bandeja del sistema disponible
            self.show_popup(title, message)