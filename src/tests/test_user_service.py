import unittest
import os
from src.app.business.UserService import UserService
from src.app.models.User import User
from src.app.business.DataService import DataService
from src.app.exceptions.UserNotFoundException import UserNotFoundException


class TestUserService(unittest.TestCase):
    def setUp(self):
        # Clear existing user data before each test
        user_csv = os.path.join(DataService.data_folder, 'user.csv')
        if os.path.exists(user_csv):
            os.remove(user_csv)

    def test_register_user_success(self):
        user = UserService.register_user(
            username="john_doe", email="john@example.com", password="password123",
            age=30, country="USA", town="New York", tags=["tech", "gaming"]
        )
        self.assertEqual(user.username, "john_doe")
        self.assertEqual(user.email, "john@example.com")

    def test_register_user_duplicate_email(self):
        UserService.register_user(
            username="john_doe", email="john@example.com", password="password123",
            age=30, country="USA", town="New York", tags=["tech", "gaming"]
        )
        with self.assertRaises(ValueError) as context:
            UserService.register_user(
                username="jane_doe", email="john@example.com", password="password123",
                age=25, country="Canada", town="Toronto", tags=["music"]
            )
        self.assertIn("User with this email already exists", str(context.exception))

    def test_authenticate_user_success(self):
        UserService.register_user(
            username="john_doe", email="john@example.com", password="password123",
            age=30, country="USA", town="New York", tags=["tech", "gaming"]
        )
        user = UserService.authenticate_user(email="john@example.com", password="password123")
        self.assertEqual(user.email, "john@example.com")

    def test_authenticate_user_invalid(self):
        with self.assertRaises(ValueError) as context:
            UserService.authenticate_user(email="invalid@example.com", password="password123")
        self.assertIn("Invalid email or password", str(context.exception))

    def test_update_user_success(self):
        user = UserService.register_user(
            username="john_doe", email="john@example.com", password="password123",
            age=30, country="USA", town="New York", tags=["tech", "gaming"]
        )
        updated_user = UserService.update_profile(user.id, town="Los Angeles")
        self.assertEqual(updated_user.town, "Los Angeles")

    def test_delete_user_success(self):
        user = UserService.register_user(
            username="john_doe", email="john@example.com", password="password123",
            age=30, country="USA", town="New York", tags=["tech", "gaming"]
        )
        result = UserService.delete_user(user.id)
        self.assertTrue(result)

    def test_delete_user_not_found(self):
        with self.assertRaises(UserNotFoundException) as context:
            UserService.delete_user("invalid_id")
        self.assertIn("User with id invalid_id not found", str(context.exception))


if __name__ == '__main__':
    unittest.main()
