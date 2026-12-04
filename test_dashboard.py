import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import urlopen
from unittest.mock import patch
from dashboard import Handler

class DashboardTests(unittest.TestCase):
    @patch("dashboard.snapshot",return_value={"cpu_percent":12,"memory_percent":23,"disk_percent":34})
    def test_api_and_page(self, sample):
        with ThreadingHTTPServer(("127.0.0.1",0),Handler) as server:
            worker=threading.Thread(target=server.serve_forever,daemon=True)
            worker.start()
            try:
                base=f"http://127.0.0.1:{server.server_port}"
                with urlopen(base+"/api/metrics",timeout=3) as response:
                    self.assertEqual(json.load(response)["cpu_percent"],12)
                with urlopen(base,timeout=3) as response:
                    self.assertIn(b"PULSE",response.read())
            finally:
                server.shutdown()
                worker.join(3)
