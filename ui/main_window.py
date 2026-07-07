import logging
from datetime import datetime
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter
from PyQt6.QtCore import Qt
from ui.clock_display import ClockDisplay
from ui.smartwatch_renderer import SmartwatchRenderer
from ui.dashboard import Dashboard
from ui.skin_selector import SkinSelector
from core.clock import ClockEngine
from core.alarm_manager import AlarmManager
from core.event_manager import EventManager
from core.notification_manager import NotificationManager

logger = logging.getLogger(__name__)

class MainWindow(QMainWindow):
    """Ventana principal de la aplicación Smart Clock."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Clock - Tu Reloj Inteligente")
        self.resize(1200, 800)
        
        # Inicializar managers
        self.clock_engine = ClockEngine()
        self.alarm_manager = AlarmManager()
        self.event_manager = EventManager()
        self.notification_manager = NotificationManager(self)
        
        self._setup_ui()
        self._connect_signals()
        
        logger.info("MainWindow inicializada correctamente.")

    def _setup_ui(self):
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # Splitter horizontal (Reloj | Dashboard)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Panel izquierdo: Reloj
        left_panel = QWidget()
        left_layout = QVBoxLayout()
        
        self.clock_display = ClockDisplay()
        self.smartwatch_renderer = SmartwatchRenderer()
        self.skin_selector = SkinSelector(self.smartwatch_renderer)
        
        left_layout.addWidget(self.clock_display, stretch=2)
        left_layout.addWidget(self.smartwatch_renderer, stretch=2)
        left_layout.addWidget(self.skin_selector, stretch=1)
        
        left_panel.setLayout(left_layout)
        
        # Panel derecho: Dashboard
        right_panel = QWidget()
        right_layout = QVBoxLayout()
        
        self.dashboard = Dashboard(self.alarm_manager, self.event_manager)
        
        right_layout.addWidget(self.dashboard)
        right_panel.setLayout(right_layout)
        
        # Agregar paneles al splitter
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([500, 700])  # Tamaño inicial
        
        main_layout.addWidget(splitter)
        central_widget.setLayout(main_layout)

    def _connect_signals(self):
        """Conecta las señales del motor del reloj con los widgets visuales."""
        self.clock_engine.time_updated.connect(self.clock_display.update_time)
        self.clock_engine.date_updated.connect(self.clock_display.update_date)
        self.clock_engine.time_updated.connect(self.smartwatch_renderer.update_time)
        
        # Verificar alarmas cada segundo
        self.clock_engine.second_tick.connect(self._check_alarms)
        
        # Señal del skin selector
        self.skin_selector.skin_changed.connect(self._on_skin_changed)
        
        logger.info("Señales conectadas correctamente.")

    def _check_alarms(self):
        """Verifica si alguna alarma debe sonar en este momento."""
        now = datetime.now()
        triggered_alarms = self.alarm_manager.check_alarms(now)
        
        for alarm in triggered_alarms:
            logger.info(f"⏰ Alarma disparada: {alarm['label']}")
            self.notification_manager.show_tray_notification(
                "⏰ Alarma",
                f"{alarm['label']} - {alarm['time']}"
            )
            # Aquí podrías reproducir un sonido de alarma
            # from PyQt6.QtMultimedia import QSoundEffect
            # sound = QSoundEffect()
            # sound.setSource(QUrl.fromLocalFile(str(SOUNDS_DIR / "alarm_default.wav")))
            # sound.play()

    def _on_skin_changed(self, skin_name: str):
        """Maneja el cambio de skin."""
        logger.info(f"Skin cambiado a: {skin_name}")
        # Aquí podrías guardar la preferencia en settings.json