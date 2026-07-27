import logging
from datetime import datetime, timezone

from PyQt6.QtCore import QObject, QTimer, pyqtSignal

from config.settings import UPDATE_INTERVAL_MS

logger = logging.getLogger(__name__)


class ClockEngine(QObject):
    """Motor principal del reloj. Emite señales cada segundo con la hora y fecha actual."""

    time_updated = pyqtSignal(str)
    date_updated = pyqtSignal(str)
    second_tick = pyqtSignal()  # Señal útil para verificar alarmas cada segundo

    def __init__(self):
        super().__init__()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(UPDATE_INTERVAL_MS)
        logger.info("ClockEngine iniciado correctamente.")
        self._tick()  # Emitir inmediatamente al iniciar

    def _tick(self):
        # CORRECCIÓN: Pasar timezone.utc para cumplir con Ruff DTZ005
        now = datetime.now(timezone.utc)

        self.time_updated.emit(now.strftime("%H:%M:%S"))
        self.date_updated.emit(now.strftime("%A, %d %B %Y"))
        self.second_tick.emit()
