import unittest
from src.app import app


class TestPostService(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_create_post_success(self):
        # Define the post data to be sent in the request
        post_data = {
            'title': 'My Test Post',
            'content': 'This is the content for the test post',
            'author': 1
        }

        # Send a POST request to the endpoint
        response = self.app.post('/api/community/1/post', json=post_data)

        # Assert that the post was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn('Post created successfully', response.get_data(as_text=True))

    def test_create_post_missing_title(self):
        # Post data with missing title
        post_data = {
            'content': 'This post has no title',
            'author': 1
        }

        # Send a POST request to the endpoint
        response = self.app.post('/api/community/1/post', json=post_data)

        # Assert that a validation error occurs
        self.assertEqual(response.status_code, 400)
        self.assertIn('Title is required', response.get_data(as_text=True))

    def test_get_post_success(self):
        # Create the post to be retrieved
        post_data = {
            'title': 'My Test Post',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.app.post('/api/community/1/post', json=post_data)

        # Get the post ID from the response
        post_id = post.get_json()['id']

        # Send a GET request to the endpoint
        response = self.app.get(f'/api/community/1/post/{post_id}')

        # Assert that the post was retrieved successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn('My Test Post', response.get_data(as_text=True))


if __name__ == '__main__':
    unittest.main()
