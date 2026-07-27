import logging

logger = logging.getLogger(__name__)


class WeatherAPI:
    """Integración con API del clima (mock por ahora)."""

    def __init__(self, api_key: str, city: str):
        self.api_key = api_key
        self.city = city
        self.current_weather: dict | None = None

    def get_current_weather(self) -> dict:
        """Obtiene el clima actual (mock)."""
        if not self.api_key:
            logger.warning("API Key no configurada. Usando datos mock.")

        self.current_weather = {
            "city": self.city,
            "temperature": 22.5,
            "condition": "Soleado",
            "humidity": 45,
        }
        logger.info(f"Clima actual obtenido para {self.city}.")
        return self.current_weather
