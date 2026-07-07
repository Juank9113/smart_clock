import unittest
import tempfile
from pathlib import Path
from core.event_manager import EventManager
from config.paths import EVENTS_FILE

class TestEventManager(unittest.TestCase):
    def setUp(self):
        self.test_file = Path(tempfile.mktemp(suffix='.json'))
        EVENTS_FILE = self.test_file
        self.manager = EventManager()

    def tearDown(self):
        if self.test_file.exists():
            self.test_file.unlink()

    def test_add_event(self):
        """Test añadir un evento."""
        event = self.manager.add_event("Test Event", "2024-12-31", "23:59", "Año nuevo")
        self.assertEqual(event["title"], "Test Event")
        self.assertEqual(event["date"], "2024-12-31")

    def test_get_upcoming_events(self):
        """Test obtener eventos próximos."""
        self.manager.add_event("Past Event", "2020-01-01")
        self.manager.add_event("Future Event", "2030-01-01")
        
        upcoming = self.manager.get_upcoming_events()
        self.assertEqual(len(upcoming), 1)
        self.assertEqual(upcoming[0]["title"], "Future Event")

if __name__ == '__main__':
    unittest.main()