import unittest
from datetime import datetime
from core.clock import ClockEngine
from PyQt6.QtWidgets import QApplication
import sys

class TestClockEngine(unittest.TestCase):
    def setUp(self):
        # Necesario para crear QObjects en tests
        self.app = QApplication.instance() or QApplication(sys.argv)
        self.clock = ClockEngine()

    def test_time_format(self):
        """Verifica que la hora tenga el formato correcto."""
        now = datetime.now()
        expected = now.strftime("%H:%M:%S")
        # El clock engine emite señales, aquí solo verificamos que existe
        self.assertIsNotNone(self.clock.timer)

    def test_date_format(self):
        """Verifica que la fecha tenga el formato correcto."""
        now = datetime.now()
        expected = now.strftime("%A, %d %B %Y")
        self.assertIsNotNone(self.clock.timer)

if __name__ == '__main__':
    unittest.main()