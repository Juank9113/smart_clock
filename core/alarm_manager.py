import logging
import uuid
from datetime import datetime, timezone

from config.paths import ALARMS_FILE
from data.storage import Storage

logger = logging.getLogger(__name__)


class AlarmManager:
    """Gestiona el ciclo de vida completo de las alarmas (CRUD) y su verificación."""

    def __init__(self):
        self.alarms: list[dict] = Storage.load_json(ALARMS_FILE, [])
        logger.info(f"AlarmManager: Cargadas {len(self.alarms)} alarmas.")

    def get_all_alarms(self) -> list[dict]:
        return self.alarms

    def add_alarm(
        self, time: str, label: str, days: list[int] | None = None, enabled: bool = True
    ) -> dict:
        if days is None:
            days = list(range(7))  # 0=Lunes, 6=Domingo

        new_alarm = {
            "id": str(uuid.uuid4()),
            "time": time,  # Formato "HH:MM"
            "label": label,
            "days": days,  # Lista de días de la semana (0-6)
            "enabled": enabled,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        self.alarms.append(new_alarm)
        self._save()
        logger.info(f"Alarma añadida: {new_alarm['label']} a las {time}")
        return new_alarm

    def update_alarm(self, alarm_id: str, **kwargs) -> bool:
        for alarm in self.alarms:
            if alarm["id"] == alarm_id:
                alarm.update(kwargs)
                self._save()
                return True
        return False

    def delete_alarm(self, alarm_id: str) -> bool:
        initial_count = len(self.alarms)
        self.alarms = [a for a in self.alarms if a["id"] != alarm_id]
        if len(self.alarms) < initial_count:
            self._save()
            return True
        return False

    def toggle_alarm(self, alarm_id: str) -> bool:
        """Alterna el estado de activación de una alarma específica."""
        for alarm in self.alarms:
            if alarm["id"] == alarm_id:
                alarm["enabled"] = not alarm["enabled"]
                self._save()
                return alarm["enabled"]
        return False

    def check_alarms(self, current_time: datetime) -> list[dict]:
        """Revisa si alguna alarma debe sonar en el minuto y día actual."""
        triggered = []
        current_hm = current_time.strftime("%H:%M")
        current_day = current_time.weekday()

        for alarm in self.alarms:
            if (
                alarm["enabled"]
                and alarm["time"] == current_hm
                and current_day in alarm["days"]
            ):
                triggered.append(alarm)
        return triggered

    def _save(self):
        Storage.save_json(ALARMS_FILE, self.alarms)
