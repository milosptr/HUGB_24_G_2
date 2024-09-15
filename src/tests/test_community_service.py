import unittest
import uuid
from src.tests.base_test import BaseTest
    
    
class TestCommunityService(BaseTest):
    
    def test_create_community_success(self):
        '''
        Test that a community can be created successfully'''
        # Generate a unique community name using a UUID
        short_uid = str(uuid.uuid4())[:8]
        unique_name = f'Test Community {short_uid}'
    
        # Define the community data with the unique name
        community_data = {
            'name': unique_name,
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
        '''
        Test that a community with the same name cannot be created'''
        short_uid = str(uuid.uuid4())[:8]
        unique_name = f'Test Fail Community {short_uid}'
        # Define the community data to be sent in the request
        community_data = {
            'name': unique_name,
            'description': 'This is a test community that should fail',
            'tags': ['test', 'community', 'coding'],
            'members': ['ghettoboy123'],
            'admins': ['ghettoboy69']
        }
    
        # Send a POST request to the endpoint to create the community
        response = self.create_community(community_data)
    
        # Assert that the community was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn('Community created successfully', response.get_data(as_text=True))
    
        # Attempt to create the same community again (should fail)
        response = self.create_community(community_data)
    
        # Assert that the community creation failed due to duplication
        self.assertEqual(response.status_code, 400)
        self.assertIn('Community already exists', response.get_data(as_text=True))
    
    def test_get_community_by_id(self):
        '''
        Test that a community can be retrieved by its ID'''
        short_uid = str(uuid.uuid4())[:8]
        unique_name = f'Test Get Community {short_uid}'
    
        # Define the community data to be sent in the request
        community_data = {
            'name': unique_name,
            'description': 'This is a test community',
            'tags': ['test', 'community', 'coding'],
            'admins': ['ghettoboy69']
        }
    
        # Send a POST request to the endpoint to create the community
        response = self.create_community(community_data)
    
        # Assert that the community was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn('Community created successfully', response.get_data(as_text=True))
    
        # Try to parse the response as JSON and extract the community ID
        try:
            response_data = response.get_json()
            community_id = response_data['community']['id']

        except TypeError:
            self.fail("Response is not in JSON format")
    
        # Send a GET request to the endpoint to get the community by its ID
        response = self.app.get(f'/api/community/{community_id}')

    
        # Assert that the community was retrieved successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn(unique_name, response.get_data(as_text=True))

    def test_get_community_by_id_fail(self):
        '''
        Test that a community that doesn't exist cannot be retrieved'''
        # Send a GET request to the endpoint to get a community that doesn't exist
        response = self.app.get('/api/community/123')
    
        # Assert that the community was not found
        self.assertEqual(response.status_code, 404)
        self.assertIn('Community not found', response.get_data(as_text=True))


    def test_update_community_success(self):
        '''
        Test that a community can be updated successfully'''
        short_uid = str(uuid.uuid4())[:8]
        unique_name = f'Test Update Community {short_uid}'
    
        # Define the community data to be sent in the request
        community_data = {
            'name': unique_name,
            'description': 'This is a test community',
            'tags': ['test', 'community', 'coding'],
            'admins': ['ghettoboy69']
        }
    
        # Send a POST request to the endpoint to create the community
        response = self.create_community(community_data)
    
        # Assert that the community was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn('Community created successfully', response.get_data(as_text=True))
    
        # Try to parse the response as JSON and extract the community ID
        try:
            response_data = response.get_json()
            community_id = response_data['community']['id']
    
        except TypeError:
            self.fail("Response is not in JSON format")
    
        # New data for the community
        new_community_data = {
            'name': 'Updated Test Community',
            'description': 'This is the updated description for the test community',
            'tags': ['test', 'community', 'coding', 'updated'],
            'admins': ['ghettoboy69', 'new_admin'],
            'members': ['ghettoboy69', 'new_member']
            ,'posts': ['ghettoboy69', 'new_post']
        }
    
        # Send a PUT request to the endpoint
        response = self.app.put(f'/api/community/{community_id}', json=new_community_data)
    
        # Assert that the community was updated successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn('Community updated successfully', response.get_data(as_text=True))
        self.assertIn('Updated Test Community', response.get_data(as_text=True))

    def test_update_community_fail(self):
        '''
        Test that a community that doesn't exist cannot be updated'''
        not_found_id = str(uuid.uuid4())[:8]
        new_community_data = {
            'name': 'Updated Test That should not be found Community',
            'description': 'This is the updated description for the test community',
            'tags': ['test', 'community', 'coding', 'updated'],
            'admins': ['ghettoboy69', 'new_admin'],
            'members': ['ghettoboy69', 'new_member']
            ,'posts': ['ghettoboy69', 'new_post']
        }
        # Send a PUT request to the endpoint to update a community that doesn't exist
        response = self.app.put('/api/community/{not_found_id}', json=new_community_data)
    
        # Assert that the community was not found
        self.assertEqual(response.status_code, 404)
        self.assertIn('Community not found', response.get_data(as_text=True))

    
    
if __name__ == '__main__':
    unittest.main()
    
    