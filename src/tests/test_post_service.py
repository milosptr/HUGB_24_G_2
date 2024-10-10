import uuid
from src.tests.base_test import BaseTest


class TestPostService(BaseTest):
    def setUp(self):
        super().setUp()
        self.authenticate_moderator()

    def test_create_post_success(self):
        # Define the post data to be sent in the request
        post_data = {
            "title": "What is the best place to visit in this city?",
            "content": "I am new to this city and would like to know the best places to visit. Any suggestions?",
            "author": 1,
        }

        # Send a POST request to the endpoint
        response = self.create_post(1, post_data)

        # Assert that the post was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn("Post created successfully", response.get_data(as_text=True))

    def test_create_post_missing_fields(self):
        # Post data with missing title
        post_data = {"content": "This post has no title", "author": 1}

        # Send a POST request to the endpoint
        response = self.create_post(1, post_data)

        # Assert that a validation error occurs
        self.assertEqual(response.status_code, 400)
        self.assertIn("Title is required", response.get_data(as_text=True))

        # Post data with missing content
        post_data = {"title": "This post has no content", "author": 1}

        # Send a POST request to the endpoint
        response = self.create_post(1, post_data)

        # Assert that a validation error occurs
        self.assertEqual(response.status_code, 400)
        self.assertIn("Content is required", response.get_data(as_text=True))

        # Post data with missing author
        post_data = {
            "title": "This post has no author",
            "content": "This post has no author",
        }

        # Send a POST request to the endpoint
        response = self.create_post(1, post_data)

        # Assert that a validation error occurs
        self.assertEqual(response.status_code, 400)
        self.assertIn("Author is required", response.get_data(as_text=True))

    def test_get_post_success(self):
        # Create the post to be retrieved
        post_data = {
            "title": "What is the best place to visit in this city?",
            "content": "I am new to this city and would like to know the best places to visit. Any suggestions?",
            "author": 1,
        }
        post = self.create_post(1, post_data)

        # Get the post ID from the response
        post_id = post.get_json()["post"]["id"]

        # Send a GET request to the endpoint
        response = self.app.get(f"/api/community/1/post/{post_id}")

        # Assert that the post was retrieved successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "What is the best place to visit in this city?",
            response.get_data(as_text=True),
        )

    def test_get_post_not_found(self):
        # Send a GET request for a non-existent post
        post_id = str(uuid.uuid4())
        response = self.app.get(f"/api/community/1/post/{post_id}")

        # Assert that the post was not found
        self.assertEqual(response.status_code, 404)
        self.assertIn("Post not found", response.get_data(as_text=True))

    def test_update_post_success(self):
        # Create the post to be updated
        post_data = {
            "title": "My Test Post",
            "content": "This is the content for the test post",
            "author": 1,
        }
        post = self.create_post(1, post_data)

        self.assertIn("Post created successfully", post.get_data(as_text=True))
        self.assertIn("My Test Post", post.get_data(as_text=True))

        # Get the post ID from the response
        post_id = post.get_json()["post"]["id"]

        # New data for the post
        new_post_data = {
            "title": "Updated Test Post",
            "content": "This is the updated content for the test post",
            "author": 1,
        }

        # Send a PUT request to the endpoint
        response = self.app.put(f"/api/community/1/post/{post_id}", json=new_post_data)

        # Assert that the post was updated successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn("Post updated successfully", response.get_data(as_text=True))
        self.assertIn("Updated Test Post", response.get_data(as_text=True))

    def test_update_post_missing_fields(self):
        # Create the post to be updated
        post_data = {
            "title": "My Test Post",
            "content": "This is the content for the test post",
            "author": 1,
        }
        post = self.create_post(1, post_data)

        self.assertIn("Post created successfully", post.get_data(as_text=True))
        self.assertIn("My Test Post", post.get_data(as_text=True))

        # Get the post ID from the response
        post_id = post.get_json()["post"]["id"]

        # New data for the post with missing title
        new_post_data = {
            "content": "This is the updated content for the test post",
            "author": 1,
        }

        # Send a PUT request to the endpoint
        response = self.app.put(f"/api/community/1/post/{post_id}", json=new_post_data)

        # Assert that a validation error occurs
        self.assertEqual(response.status_code, 400)
        self.assertIn("Title is required", response.get_data(as_text=True))

        # New data for the post with missing content
        new_post_data = {"title": "Updated Test Post", "author": 1}

        # Send a PUT request to the endpoint
        response = self.app.put(f"/api/community/1/post/{post_id}", json=new_post_data)

        # Assert that a validation error occurs
        self.assertEqual(response.status_code, 400)
        self.assertIn("Content is required", response.get_data(as_text=True))

        # New data for the post with missing author
        new_post_data = {
            "title": "Updated Test Post",
            "content": "This is the updated content for the test post",
        }

        # Send a PUT request to the endpoint
        response = self.app.put(f"/api/community/1/post/{post_id}", json=new_post_data)

        # Assert that a validation error occurs
        self.assertEqual(response.status_code, 400)
        self.assertIn("Author is required", response.get_data(as_text=True))

    def test_update_post_not_found(self):
        # Send a PUT request for a non-existent post
        post_id = str(uuid.uuid4())
        new_post_data = {
            "title": "Updated Test Post",
            "content": "This is the updated content for the test post",
            "author": 1,
        }
        response = self.app.put(f"/api/community/1/post/{post_id}", json=new_post_data)

        # Assert that the post was not found
        self.assertEqual(response.status_code, 404)
        self.assertIn("Post not found", response.get_data(as_text=True))

    def test_delete_post_success(self):
        # Create the post to be deleted
        post_data = {
            "title": "My Test Post",
            "content": "This is the content for the test post",
            "author": 1,
        }
        post = self.create_post(1, post_data)

        # Get the post ID from the response
        post_id = post.get_json()["post"]["id"]

        # Send a DELETE request to the endpoint
        response = self.app.delete(f"/api/community/1/post/{post_id}")

        # Assert that the post was deleted successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn("Post deleted successfully", response.get_data(as_text=True))

    def test_delete_post_not_found(self):
        # Send a DELETE request for a non-existent post
        post_id = str(uuid.uuid4())
        response = self.app.delete(f"/api/community/1/post/{post_id}")

        # Assert that the post was not found
        self.assertEqual(response.status_code, 404)
        self.assertIn("Post not found", response.get_data(as_text=True))
