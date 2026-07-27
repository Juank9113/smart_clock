"""Pruebas unitarias para el gestor de eventos (core.event_manager)."""

import json
from pathlib import Path

from core.event_manager import EventManager


class TestEventManager:
    """Suite de pruebas para core.event_manager.EventManager."""

    def test_add_event(self, mock_events_file: Path) -> None:
        """Test añadir un evento."""
        manager = EventManager()
        event = manager.add_event(
            title="Test Event",
            date="2099-12-31",  # Fecha futura para que aparezca en upcoming
            time="18:00",
            description="New Year's Eve Test",
        )

        assert event["title"] == "Test Event"
        assert event["date"] == "2099-12-31"
        assert event["time"] == "18:00"
        assert "id" in event

        # Verificar persistencia en el archivo temporal
        data = json.loads(mock_events_file.read_text(encoding="utf-8"))
        assert len(data) == 1

    def test_delete_event(self, mock_events_file: Path) -> None:
        """Test eliminar un evento."""
        manager = EventManager()
        event = manager.add_event(title="Delete Test", date="2099-01-01", time="00:00")

        result = manager.delete_event(event["id"])
        assert result is True

        # Verificar que el archivo temporal quedó vacío
        data = json.loads(mock_events_file.read_text(encoding="utf-8"))
        assert len(data) == 0

        # Intentar borrar un ID inexistente debe retornar False
        assert manager.delete_event("non-existent-id") is False

    def test_get_upcoming_events(self, mock_events_file: Path) -> None:
        """Verifica que se recuperan los eventos futuros."""
        manager = EventManager()
        manager.add_event(title="Future", date="2099-12-31", time="12:00")

        upcoming = manager.get_upcoming_events()
        assert len(upcoming) >= 1
        assert upcoming[0]["title"] == "Future"
