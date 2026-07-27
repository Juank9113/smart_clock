"""Pruebas unitarias para el gestor de alarmas (core.alarm_manager)."""

import json
from datetime import datetime, timezone
from pathlib import Path

from core.alarm_manager import AlarmManager


class TestAlarmManager:
    """Suite de pruebas para core.alarm_manager.AlarmManager."""

    def test_add_alarm(self, mock_alarms_file: Path) -> None:
        """Test añadir una alarma."""
        manager = AlarmManager()
        alarm = manager.add_alarm(
            time="08:00", label="Test Alarm", days=[0, 1, 2, 3, 4]
        )

        assert alarm["time"] == "08:00"
        assert alarm["label"] == "Test Alarm"
        assert alarm["enabled"] is True

        # Verificar que se guardó en el archivo temporal
        data = json.loads(mock_alarms_file.read_text(encoding="utf-8"))
        assert len(data) == 1

    def test_delete_alarm(self, mock_alarms_file: Path) -> None:
        """Test eliminar una alarma."""
        manager = AlarmManager()
        alarm = manager.add_alarm(time="09:00", label="Delete Test")
        alarm_id = alarm["id"]

        result = manager.delete_alarm(alarm_id)
        assert result is True
        assert len(manager.get_all_alarms()) == 0

    def test_toggle_alarm(self, mock_alarms_file: Path) -> None:
        """Test activar/desactivar alarma."""
        manager = AlarmManager()
        alarm = manager.add_alarm(time="10:00", label="Toggle Test")
        alarm_id = alarm["id"]

        # Desactivar
        result_1 = manager.toggle_alarm(alarm_id)
        assert result_1 is False

        # Reactivar
        result_2 = manager.toggle_alarm(alarm_id)
        assert result_2 is True

    def test_check_alarms_triggered(self, mock_alarms_file: Path) -> None:
        """Verifica que las alarmas se disparan en la hora y día correctos."""
        manager = AlarmManager()
        # 2 de octubre de 2023 fue un lunes (weekday() == 0)
        manager.add_alarm(time="15:30", label="Monday Alarm", days=[0])
        manager.add_alarm(time="15:30", label="Tuesday Alarm", days=[1])

        # Simular que es lunes a las 15:30 UTC
        mock_time = datetime(2023, 10, 2, 15, 30, tzinfo=timezone.utc)
        triggered = manager.check_alarms(mock_time)

        assert len(triggered) == 1
        assert triggered[0]["label"] == "Monday Alarm"
