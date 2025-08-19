import unittest
from examples.a02_dataclass_usage.user import User

class TestUser(unittest.TestCase):

    def setUp(self):
        self.user = User(name="Saburo", age=40, email="saburo@example.com")

    def test_user_creation(self):
        self.assertEqual(self.user.name, "Saburo")
        self.assertEqual(self.user.age, 40)
        self.assertEqual(self.user.email, "saburo@example.com")

    def test_to_dict(self):
        expected_dict = {"name": "Saburo", "age": 40, "email": "saburo@example.com"}
        self.assertEqual(self.user.to_dict(), expected_dict)

    def test_immutability(self):
        with self.assertRaises(AttributeError):
            self.user.name = "Shiro"

if __name__ == '__main__':
    unittest.main()