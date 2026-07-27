"""Pruebas unitarias para el motor del reloj (core.clock)."""

import sys

import pytest
from PyQt6.QtWidgets import QApplication

from core.clock import ClockEngine


@pytest.fixture(scope="session", autouse=True)
def qapp() -> QApplication:
    """
    Crea una instancia de QApplication para las pruebas de Qt.
    scope='session' asegura que solo se cree una vez para todas las pruebas.
    """
    app = QApplication.instance()

    # CORRECCIÓN PYLANCE: Usar isinstance() en lugar de 'is None'
    # Esto garantiza a Pylance que 'app' es estrictamente de tipo QApplication
    if not isinstance(app, QApplication):
        app = QApplication(sys.argv)

    return app


class TestClockEngine:
    """Suite de pruebas para core.clock.ClockEngine."""

    def test_initialization(self, qapp: QApplication) -> None:
        """Verifica que el motor se inicializa y el timer se activa."""
        engine = ClockEngine()
        assert engine.timer.isActive()

    def test_tick_emits_signals(self, qapp: QApplication) -> None:
        """Verifica que el método _tick emite las señales con el formato correcto."""
        engine = ClockEngine()

        time_received: list[str] = []
        date_received: list[str] = []

        engine.time_updated.connect(lambda t: time_received.append(t))
        engine.date_updated.connect(lambda d: date_received.append(d))

        # Disparamos el tick manualmente para no tener que esperar al timer real
        engine._tick()

        assert len(time_received) == 1
        assert len(date_received) == 1
        assert len(time_received[0]) == 8  # Formato HH:MM:SS
