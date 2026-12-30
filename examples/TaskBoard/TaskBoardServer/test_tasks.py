from http.client import HTTPConnection
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import json
import unittest

from server import create_server


class TaskTest(unittest.TestCase):
    def test_create_and_reload(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "test.sqlite"
            for first in (True, False):
                with create_server(path) as app:
                    worker = Thread(target=app.serve_forever, daemon=True)
                    worker.start()
                    client = HTTPConnection(*app.server_address, timeout=5)
                    try:
                        if first:
                            for title, status in [("  ", 400), ("Demo", 201)]:
                                client.request("POST", "/tasks", json.dumps({"title": title}),
                                               {"Content-Type": "application/json"})
                                response = client.getresponse()
                                response.read()
                                self.assertEqual(response.status, status)
                        client.request("GET", "/tasks")
                        self.assertEqual(json.load(client.getresponse()), [{"id": 1, "title": "Demo"}])
                    finally:
                        client.close()
                        app.shutdown()
                        worker.join()


if __name__ == "__main__":
    unittest.main()
