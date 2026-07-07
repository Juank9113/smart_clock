import logging
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt
from config.themes import THEMES
from config.settings import DEFAULT_THEME

logger = logging.getLogger(__name__)

class ClockDisplay(QWidget):
    """Widget que muestra la hora y fecha actual con estilos personalizables."""
    
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.theme = THEMES.get(DEFAULT_THEME, THEMES["dark"])
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Etiqueta de hora
        self.time_label = QLabel("00:00:00")
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setStyleSheet(f"""
            font-size: 96px; 
            font-weight: bold; 
            color: {self.theme['accent_color']};
            font-family: 'Digital-7', 'Courier New', monospace;
        """)
        
        # Etiqueta de fecha
        self.date_label = QLabel("Cargando...")
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.date_label.setStyleSheet(f"""
            font-size: 28px; 
            color: {self.theme['text_color']};
            font-family: 'Segoe UI', Arial, sans-serif;
        """)

        layout.addStretch()
        layout.addWidget(self.time_label)
        layout.addWidget(self.date_label)
        layout.addStretch()
        
        self.setLayout(layout)
        logger.info("ClockDisplay inicializado.")

    def update_time(self, time_str: str):
        """Actualiza la hora mostrada."""
        self.time_label.setText(time_str)

    def update_date(self, date_str: str):
        """Actualiza la fecha mostrada."""
        self.date_label.setText(date_str)

    def set_theme(self, theme_name: str):
        """Cambia el tema visual del reloj."""
        if theme_name in THEMES:
            self.theme = THEMES[theme_name]
            self._setup_ui()
            logger.info(f"Tema cambiado a: {theme_name}")