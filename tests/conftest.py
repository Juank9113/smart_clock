"""Configuración y fixtures compartidos para las pruebas con pytest."""

from pathlib import Path

import pytest


@pytest.fixture
def mock_alarms_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Crea un archivo JSON temporal y parchea la ruta global de alarmas."""
    file_path = tmp_path / "test_alarms.json"
    file_path.write_text("[]", encoding="utf-8")
    monkeypatch.setattr("core.alarm_manager.ALARMS_FILE", file_path)
    return file_path


@pytest.fixture
def mock_events_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Crea un archivo JSON temporal y parchea la ruta global de eventos."""
    file_path = tmp_path / "test_events.json"
    file_path.write_text("[]", encoding="utf-8")
    monkeypatch.setattr("core.event_manager.EVENTS_FILE", file_path)
    return file_path
