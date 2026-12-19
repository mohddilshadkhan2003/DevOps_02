import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / "docker" / "src"))

from backend import main


class HealthEndpointTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "health.sqlite3"
        self.datastore_url = f"sqlite:///{self.database_path}"
        self.datastore_patcher = patch.object(main, "DATASTORE_URL", self.datastore_url)
        self.datastore_patcher.start()
        self.addCleanup(self.datastore_patcher.stop)
        self.addCleanup(self.temp_dir.cleanup)
        self.client = main.app.test_client()

    def test_health_endpoint_checks_database_without_recording_each_probe(self):
        for _ in range(10):
            response = self.client.get("/health")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json["status"], "healthy")

        with sqlite3.connect(self.database_path) as connection:
            tables = connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            ).fetchall()

        self.assertEqual(tables, [])


if __name__ == "__main__":
    unittest.main()
