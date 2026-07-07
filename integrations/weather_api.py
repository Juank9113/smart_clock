import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)

class WeatherAPI:
    """Integración con API del clima (placeholder para futuras implementaciones)."""
    
    def __init__(self, api_key: str = "", city: str = "Madrid"):
        self.api_key = api_key
        self.city = city
        self.current_weather: Optional[Dict] = None

    def get_current_weather(self) -> Dict:
        """Obtiene el clima actual (mock por ahora)."""
        if not self.api_key:
            logger.warning("API Key de clima no configurada. Retornando datos mock.")
            return {
                "temperature": 22,
                "condition": "Soleado",
                "humidity": 45,
                "icon": "sun"
            }
        
        # TODO: Implementar llamada real a OpenWeatherMap o similar
        # import requests
        # url = f"http://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={self.api_key}&units=metric"
        # response = requests.get(url)
        # return response.json()
        
        return self.current_weather or {}