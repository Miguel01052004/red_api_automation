import unittest
from main import add_device, list_devices, update_device, delete_device

class TestAPI(unittest.TestCase):

    def test_add_device(self):
        data = {
            "name": "Switch Alpha",
            "username": "switch1",
            "email": "switch1@red.com"
        }
        res = add_device(data)
        self.assertEqual(res.status_code, 201)
        self.assertIn("id", res.json())

    def test_list_devices(self):
        res = list_devices()
        self.assertEqual(res.status_code, 200)
        self.assertIsInstance(res.json(), list)

    def test_update_device(self):
        data = {
            "id": 1,
            "name": "Router Beta",
            "username": "router2",
            "email": "router2@red.com"
        }
        res = update_device(1, data)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["name"], "Router Beta")

    def test_delete_device(self):
        res = delete_device(1)
        self.assertEqual(res.status_code, 200)

if __name__ == "__main__":
    unittest.main()
