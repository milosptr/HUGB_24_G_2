import unittest
import uuid

from src.tests.base_test import BaseTest


class TestCommentService(BaseTest):
    def test_create_post_comment_success(self):
        # Create the post to be commented on
        post_data = {
            'title': 'My Test Post',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.create_post(1, post_data)

        # Define the comment data to be sent in the request
        comment_data = {
            'content': 'This is a great post!',
            'user_id': 1
        }

        # Send a POST request to the endpoint
        response = self.create_comment(1, post.get_json()['post']['id'], comment_data)

        # Assert that the comment was created successfully
        self.assertEqual(response.status_code, 201)
        self.assertIn('Comment created successfully', response.get_data(as_text=True))

    def test_create_reply_comment_success(self):
        # Create the post to be commented on
        post_data = {
            'title': 'My Test Post',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.create_post(1, post_data)

        # Define the comment data to be sent in the request
        comment_data = {
            'content': 'This is a great post!',
            'user_id': 1
        }

        # Send a POST request to the endpoint
        response = self.create_comment(1, post.get_json()['post']['id'], comment_data)

        # Get the comment ID from the response
        comment_id = response.get_json()['comment']['id']

        # Define the reply comment data to be sent in the request
        reply_data = {
            'content': 'Thanks for the feedback!',
            'user_id': 2,
            'reply_to': comment_id
        }

        # Send a POST request to the endpoint
        reply_response = self.create_comment(1, post.get_json()['post']['id'], reply_data)

        # Assert that the reply comment was created successfully
        self.assertEqual(reply_response.status_code, 201)
        self.assertIn('Comment created successfully', reply_response.get_data(as_text=True))
        self.assertIn('Thanks for the feedback!', reply_response.get_data(as_text=True))

    def test_create_comment_invalid_post(self):
        # Comment on a non-existent post
        comment_data = {
            'content': 'This is a great post!',
            'user_id': 1
        }

        response = self.create_comment(1, str(uuid.uuid4()), comment_data)

        self.assertEqual(response.status_code, 404)
        self.assertIn('Post not found', response.get_data(as_text=True))

    def test_create_comment_invalid_reply_to(self):
        # Create post
        post_data = {
            'title': 'My Test Post',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.create_post(1, post_data)

        # Post a reply to a non existent comment
        comment_id = str(uuid.uuid4())
        post_id = post.get_json()['post']['id']
        reply_data = {
            'content': 'Thanks for the feedback!',
            'user_id': 2,
            'reply_to': comment_id
        }
        response = self.create_comment(1, post_id, reply_data)

        self.assertEqual(response.status_code, 404)
        self.assertIn('Comment not found', response.get_data(as_text=True))

    def test_create_comment_invalid_params(self):
        # Create post
        post_data = {
            'title': 'My Test Post',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.create_post(1, post_data)

        # Post a comment with missing content
        comment_data = {
            'user_id': 1
        }
        response = self.create_comment(1, post.get_json()['post']['id'], comment_data)

        self.assertEqual(response.status_code, 400)
        self.assertIn('Comment data must include \\"content\\"', response.get_data(as_text=True))

        # Post a comment with missing user_id
        comment_data = {
            'content': 'This is a great post!'
        }
        response = self.create_comment(1, post.get_json()['post']['id'], comment_data)

        self.assertEqual(response.status_code, 400)
        self.assertIn('Comment data must include \\"user_id\\"', response.get_data(as_text=True))

        # Post a comment with missing community_id
        comment_data = {
            'content': 'This is a great post!',
            'user_id': 1
        }
        response = self.create_comment(None, post.get_json()['post']['id'], comment_data)

        self.assertEqual(response.status_code, 404)
        self.assertIn('Post not found', response.get_data(as_text=True))

        # Post a comment with missing post_id
        comment_data = {
            'content': 'This is a great post!',
            'user_id': 1
        }
        response = self.create_comment(1, None, comment_data)

        self.assertEqual(response.status_code, 404)
        self.assertIn('Post not found', response.get_data(as_text=True))

    def test_get_comment_by_id(self):
        # Create the post to be commented on
        post_data = {
            'title': 'My Test Post',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.create_post(1, post_data)
        post_id = post.get_json()['post']['id']

        # Define the comment data to be sent in the request
        comment_data = {
            'content': 'This is a great post!',
            'user_id': 1
        }
        response = self.create_comment(1, post_id, comment_data)

        # Get the comment ID from the response
        comment_id = response.get_json()['comment']['id']

        # Send a GET request to the endpoint
        response = self.app.get(f'/api/community/1/post/{post_id}/comment/{comment_id}')

        # Assert that the comment was retrieved successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn('This is a great post!', response.get_data(as_text=True))
        self.assertIn(comment_id, response.get_data(as_text=True))

    def test_get_comment_by_id_404(self):
        # Send a GET request to the endpoint with a non-existent comment ID
        response = self.app.get(f'/api/community/1/post/1/comment/{str(uuid.uuid4())}')

        # Assert that the response status code is 404
        self.assertEqual(response.status_code, 404)
        self.assertIn('Comment not found', response.get_data(as_text=True))

    def test_get_comment_thread_for_post(self):
        # Create the post to be commented on
        post_data = {
            'title': 'My Test Post with Comments',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.create_post(1, post_data)
        post_id = post.get_json()['post']['id']

        # Define the comment data to be sent in the request
        comment_data_1 = {
            'content': 'This is a root post 1!',
            'user_id': 1
        }
        comment_data_2 = {
            'content': 'This is a root post 2!',
            'user_id': 1
        }
        response1 = self.create_comment(1, post_id, comment_data_1)
        response2 = self.create_comment(1, post_id, comment_data_2)

        # Add replies to the comments
        comment_id_1 = response1.get_json()['comment']['id']
        comment_id_2 = response2.get_json()['comment']['id']
        reply_data_1 = {
            'content': 'This is a reply to comment 1!',
            'user_id': 2,
            'reply_to': comment_id_1
        }
        reply_data_2 = {
            'content': 'This is a reply to comment 2!',
            'user_id': 2,
            'reply_to': comment_id_2
        }
        reply_1 = self.create_comment(1, post_id, reply_data_1)
        self.create_comment(1, post_id, reply_data_2)

        # Reply on a reply
        reply_1_id = reply_1.get_json()['comment']['id']
        reply_data_3 = {
            'content': 'This is a reply to reply 1!',
            'user_id': 2,
            'reply_to': reply_1_id
        }
        self.create_comment(1, post_id, reply_data_3)

        # Send a GET request to the endpoint
        response = self.app.get(f'/api/community/1/post/{post_id}/comments')

        # Assert that the comments were retrieved successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn('This is a root post 1!', response.get_data(as_text=True))
        self.assertIn('This is a root post 2!', response.get_data(as_text=True))
        self.assertIn('This is a reply to comment 1!', response.get_data(as_text=True))
        self.assertIn('This is a reply to comment 2!', response.get_data(as_text=True))

    def test_get_comment_thread_for_post_404(self):
        # Send a GET request to the endpoint with a non-existent post ID
        response = self.app.get(f'/api/community/1/post/{str(uuid.uuid4())}/comments')

        # Assert that the response status code is 404
        self.assertEqual(response.status_code, 404)
        self.assertIn('Post not found', response.get_data(as_text=True))

    def test_delete_comment(self):
        # Create the post to be commented on
        post_data = {
            'title': 'My Test Post with Comments',
            'content': 'This is the content for the test post',
            'author': 1
        }
        post = self.create_post(1, post_data)
        post_id = post.get_json()['post']['id']

        # Define the comment data to be sent in the request
        comment_data = {
            'content': 'This is a root post!',
            'user_id': 1
        }
        response = self.create_comment(1, post_id, comment_data)

        # Get the comment ID from the response
        comment_id = response.get_json()['comment']['id']

        # Send a DELETE request to the endpoint
        response = self.app.delete(f'/api/community/1/post/{post_id}/comment/{comment_id}')

        # Assert that the comment was deleted successfully
        self.assertEqual(response.status_code, 200)
        self.assertIn('Comment deleted successfully', response.get_data(as_text=True))

    def test_delete_comment_404(self):
        # Send a DELETE request to the endpoint with a non-existent comment ID
        response = self.app.delete(f'/api/community/1/post/1/comment/{str(uuid.uuid4())}')

        # Assert that the response status code is 404
        self.assertEqual(response.status_code, 404)
        self.assertIn('Comment not found', response.get_data(as_text=True))
