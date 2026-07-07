import unittest
import tempfile
import json
from pathlib import Path
from core.alarm_manager import AlarmManager
from config.paths import ALARMS_FILE

class TestAlarmManager(unittest.TestCase):
    def setUp(self):
        # Usar archivo temporal para tests
        self.test_file = Path(tempfile.mktemp(suffix='.json'))
        ALARMS_FILE = self.test_file
        self.manager = AlarmManager()

    def tearDown(self):
        if self.test_file.exists():
            self.test_file.unlink()

    def test_add_alarm(self):
        """Test añadir una alarma."""
        alarm = self.manager.add_alarm("08:00", "Test Alarm", [0, 1, 2, 3, 4])
        self.assertEqual(alarm["time"], "08:00")
        self.assertEqual(alarm["label"], "Test Alarm")
        self.assertTrue(alarm["enabled"])

    def test_delete_alarm(self):
        """Test eliminar una alarma."""
        alarm = self.manager.add_alarm("09:00", "Delete Test")
        alarm_id = alarm["id"]
        result = self.manager.delete_alarm(alarm_id)
        self.assertTrue(result)
        self.assertEqual(len(self.manager.get_all_alarms()), 0)

    def test_toggle_alarm(self):
        """Test activar/desactivar alarma."""
        alarm = self.manager.add_alarm("10:00", "Toggle Test")
        alarm_id = alarm["id"]
        
        # Desactivar
        result = self.manager.toggle_alarm(alarm_id)
        self.assertFalse(result)
        
        # Reactivar
        result = self.manager.toggle_alarm(alarm_id)
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()