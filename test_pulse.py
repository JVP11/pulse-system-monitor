import unittest
from unittest.mock import patch, Mock
from pulse import snapshot

class MonitorTests(unittest.TestCase):
    @patch("pulse.psutil.disk_usage", return_value=Mock(percent=31.0))
    @patch("pulse.psutil.virtual_memory", return_value=Mock(percent=42.0))
    @patch("pulse.psutil.cpu_percent", return_value=12.0)
    def test_snapshot(self,cpu,memory,disk):
        result = snapshot()
        self.assertEqual(result["cpu_percent"],12.0)
        self.assertEqual(result["memory_percent"],42.0)
        self.assertEqual(result["disk_percent"],31.0)
        self.assertGreater(result["timestamp"],0)
        cpu.assert_called_once_with(interval=0.5)

if __name__ == "__main__":
    unittest.main()
