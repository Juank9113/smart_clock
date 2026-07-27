import logging

logger = logging.getLogger(__name__)


class FitnessTracker:
    """Mock de integración con tracker de actividad física."""

    def __init__(self):
        self.connected = False

    def connect(self) -> bool:
        """Simula la conexión con el dispositivo."""
        self.connected = True
        logger.info("Fitness Tracker conectado.")
        return True

    def get_stats(self) -> dict:
        """Retorna estadísticas de actividad (mock)."""
        if not self.connected:
            return {"error": "No conectado"}

        return {"steps": 8500, "calories": 420, "heart_rate": 72}
