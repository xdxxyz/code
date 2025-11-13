import unittest
from src.models.user import User
from src.services.user_service import UserService

class TestUser(unittest.TestCase):

    def setUp(self):
        self.user_service = UserService()
        self.test_user = User(user_id="1", username="testuser", email="test@example.com")

    def test_registration(self):
        result = self.user_service.register(self.test_user)
        self.assertTrue(result)
        self.assertIn(self.test_user, self.user_service.get_all_users())

    def test_login(self):
        self.user_service.register(self.test_user)
        result = self.user_service.login("testuser", "password")  # Assuming password is handled
        self.assertTrue(result)

    def test_logout(self):
        self.user_service.register(self.test_user)
        self.user_service.login("testuser", "password")  # Assuming password is handled
        result = self.user_service.logout("testuser")
        self.assertTrue(result)

    def test_invalid_login(self):
        result = self.user_service.login("invaliduser", "wrongpassword")
        self.assertFalse(result)

    def tearDown(self):
        self.user_service.delete_user(self.test_user.user_id)

if __name__ == '__main__':
    unittest.main()