import unittest
import uuid
from src.tests.base_test import BaseTest

class TestUserService(BaseTest):
    
    def setUp(self):
        """Runs before each test to ensure the environment is ready."""
        super().setUp()
        # Generate a unique email for each test to avoid conflicts
        self.unique_email = f"test_{uuid.uuid4()}@example.com"

    def tearDown(self):
        """Runs after each test to clean up data."""
        # Cleanup by removing the user created in the test (if necessary)
        response = self.app.post('/api/users/login', json={'email': self.unique_email, 'password': 'password123'})
        if response.status_code == 200:
            user_id = response.get_json().get('user', {}).get('id')
            if user_id:
                self.app.delete(f'/api/users/{user_id}')
    
    def test_register_user_success(self):
        """Test successful registration of a new user via the API."""
        user_data = {
            'username': 'john_doe',
            'email': self.unique_email,  # Unique email for each test run
            'password': 'strongpassword123',
            'age': 25,
            'country': 'USA',
            'town': 'New York',
            'tags': ['tech', 'gaming']
        }

        response = self.app.post('/api/users/register', json=user_data)

        self.assertEqual(response.status_code, 201)
        self.assertIn('User registered successfully', response.get_data(as_text=True))

    def test_authenticate_user_success(self):
        """Test successful authentication of a user via the API."""
        user_data = {
            'username': 'john_doe',
            'email': self.unique_email,  
            'password': 'password123',
            'age': 25,
            'country': 'USA',
            'town': 'New York',
            'tags': ['tech', 'gaming']
        }
        self.app.post('/api/users/register', json=user_data)

        login_data = {'email': self.unique_email, 'password': 'password123'}
        response = self.app.post('/api/users/login', json=login_data)

        self.assertEqual(response.status_code, 200)
        self.assertIn('User authenticated successfully', response.get_data(as_text=True))

    def test_update_user_success(self):
        """Test successful user profile update via the API."""
        user_data = {
            'username': 'john_doe',
            'email': self.unique_email,  
            'password': 'strongpassword123',
            'age': 25,
            'country': 'USA',
            'town': 'New York',
            'tags': ['tech', 'gaming']
        }
        response = self.app.post('/api/users/register', json=user_data)
        user_id = response.get_json()['user']['id'] 

        updated_data = {'age': 26, 'town': 'Los Angeles'}
        response = self.app.put(f'/api/users/{user_id}', json=updated_data)

        self.assertEqual(response.status_code, 200)
        self.assertIn('User updated successfully', response.get_data(as_text=True))

    def test_delete_user_success(self):
        """Test successful deletion of a user via the API."""
        user_data = {
            'username': 'john_doe',
            'email': self.unique_email,  
            'password': 'strongpassword123',
            'age': 25,
            'country': 'USA',
            'town': 'New York',
            'tags': ['tech', 'gaming']
        }
        response = self.app.post('/api/users/register', json=user_data)
        user_id = response.get_json()['user']['id'] 

        response = self.app.delete(f'/api/users/{user_id}')

        self.assertEqual(response.status_code, 200)
        self.assertIn('User deleted successfully', response.get_data(as_text=True))

    def test_authenticate_user_incorrect_password(self):
        """Test authentication of a user with incorrect password."""
        user_data = {
            'username': 'john_doe',
            'email': self.unique_email,
            'password': 'password123',
            'age': 25,
            'country': 'USA',
            'town': 'New York',
            'tags': ['tech', 'gaming']
        }
        self.app.post('/api/users/register', json=user_data)

        # Try to authenticate with the wrong password
        login_data = {'email': self.unique_email, 'password': 'wrongpassword'}
        response = self.app.post('/api/users/login', json=login_data)

        self.assertEqual(response.status_code, 400)
        self.assertIn('Invalid email or password', response.get_data(as_text=True))

if __name__ == '__main__':
    unittest.main()
