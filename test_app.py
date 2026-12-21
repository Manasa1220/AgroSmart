
import unittest
import os
import tempfile
from app import app, init_db

class TestAgroSmart(unittest.TestCase):

    def setUp(self):
        self.old_dir = os.getcwd()
        self.temp_dir = tempfile.TemporaryDirectory()
        os.chdir(self.temp_dir.name)
        init_db()
        self.client = app.test_client()

    def tearDown(self):
        os.chdir(self.old_dir)
        self.temp_dir.cleanup()

    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.json["status"], "healthy")

    def check_moisture(self, moisture, expected):
        response = self.client.post("/", data={
            "farmer": "Test Farmer",
            "crop": "Tomato",
            "moisture": moisture,
            "temperature": 30,
            "humidity": 60
        }, follow_redirects=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn(expected.encode(), response.data)

    def test_low_moisture(self):
        self.check_moisture(24, "Irrigation Required")

    def test_normal_moisture(self):
        self.check_moisture(55, "Optimal Moisture")

    def test_high_moisture(self):
        self.check_moisture(85, "Excess Water")

if __name__ == "__main__":
    unittest.main()
