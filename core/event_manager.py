import logging
import uuid
from datetime import datetime, timezone

from config.paths import EVENTS_FILE
from data.storage import Storage

logger = logging.getLogger(__name__)


class EventManager:
    """Gestiona eventos, tareas y cumpleaños."""

    def __init__(self):
        self.events: list[dict] = Storage.load_json(EVENTS_FILE, [])
        logger.info(f"EventManager: Cargados {len(self.events)} eventos.")

    def get_all_events(self) -> list[dict]:
        return self.events

    def get_upcoming_events(self) -> list[dict]:
        """Retorna eventos futuros ordenados por fecha."""
        now = datetime.now(timezone.utc)
        upcoming = []
        for event in self.events:
            try:
                date_str = event["date"]
                if "T" in date_str:
                    event_date = datetime.fromisoformat(date_str)
                else:
                    # Corregido: Crear datetime con timezone directamente
                    event_date = datetime.strptime(date_str, "%Y-%m-%d").replace(
                        tzinfo=timezone.utc
                    )

                if event_date >= now.replace(hour=0, minute=0, second=0, microsecond=0):
                    upcoming.append(event)
            except (ValueError, KeyError):
                continue
        return sorted(upcoming, key=lambda x: x["date"])

    def add_event(
        self,
        title: str,
        date: str,
        time: str = "00:00",
        description: str = "",
    ) -> dict:
        new_event = {
            "id": str(uuid.uuid4()),
            "title": title,
            "date": date,  # YYYY-MM-DD
            "time": time,  # HH:MM
            "description": description,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        self.events.append(new_event)
        self._save()
        logger.info(f"Evento añadido: {title}")
        return new_event

    def delete_event(self, event_id: str) -> bool:
        initial_count = len(self.events)
        self.events = [e for e in self.events if e["id"] != event_id]
        if len(self.events) < initial_count:
            self._save()
            return True
        return False

    def _save(self):
        Storage.save_json(EVENTS_FILE, self.events)
