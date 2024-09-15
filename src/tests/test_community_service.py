import unittest
import uuid
from src.tests.base_test import BaseTest


class TestCommunityService(BaseTest):


    def test_create_community_success(self):
        # Define the community data to be sent in the request
        community_data = {
            'name': 'Test Community',
            'description': 'This is a test community',
            'tags': ['test', 'community', 'coding'],
            'admins': ['ghettoboy69']
        }

        # Send a POST request to the endpoint
        response = self.create_community(community_data)

        # Assert that the community was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn('Community created successfully', response.get_data(as_text=True))
        
    def test_create_community_fail(self):
        # Define the community data to be sent in the request
        community_data = {
            'name': 'Test Fail Community',
            'description': 'This is a test community that should fail',
            'tags': ['test', 'community', 'coding'],
            'admins': ['ghettoboy69']
        }

        # Send a POST request to the endpoint
        response = self.create_community(community_data)

        # Assert that the community was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn('Community created successfully', response.get_data(as_text=True))

        # Send a POST request to the endpoint
        response = self.create_community(community_data)

        # Assert that the community was created successfully
        self.assertEqual(response.status_code, 400)
        self.assertIn('Community already exists', response.get_data(as_text=True))

if __name__ == '__main__':
    unittest.main()
