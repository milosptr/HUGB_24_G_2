import uuid

from src.tests.base_test import BaseTest


class TestLikeService(BaseTest):
    def setUp(self):
        super().setUp()
        self.authenticate_moderator()

    def test_like_post(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Like post
        post_id = post_response.get_json()["post"]["id"]
        like_response = self.create_like("1", post_id, None, "1")

        # Assert the response
        self.assertEqual(like_response.status_code, 200)
        self.assertIn("Post liked successfully", like_response.get_data(as_text=True))

        # Like post again (should return 200 because the post is already liked)
        like_response = self.create_like("1", post_id, None, "1")
        self.assertEqual(like_response.status_code, 200)

    def test_like_post_that_does_not_exist(self):
        # Like post that does not exist
        like_response = self.create_like("1", str(uuid.uuid4()), None, "1")

        # Assert the response
        self.assertEqual(like_response.status_code, 404)
        self.assertIn("Post not found", like_response.get_data(as_text=True))

    def test_like_post_with_invalid_data(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Like post
        post_id = post_response.get_json()["post"]["id"]
        like_response = self.create_like("1", post_id, None, None)

        # Assert the response
        self.assertEqual(like_response.status_code, 400)
        self.assertIn("User ID is required", like_response.get_data(as_text=True))

    def test_unlike_post(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Like post
        post_id = post_response.get_json()["post"]["id"]
        like_response = self.create_like("1", post_id, None, "1")

        # Assert the response
        self.assertEqual(like_response.status_code, 200)
        self.assertIn("Post liked successfully", like_response.get_data(as_text=True))

        # Unlike post
        unlike_response = self.remove_like("1", post_id, None, "1")

        # Assert the response
        self.assertEqual(unlike_response.status_code, 200)
        self.assertIn(
            "Post unliked successfully", unlike_response.get_data(as_text=True)
        )

    def test_unlike_non_existing_post(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)
        post_id = post_response.get_json()["post"]["id"]

        # Unlike non-existing post
        unlike_response = self.remove_like("1", post_id, None, "1")

        # Assert the response
        self.assertEqual(unlike_response.status_code, 404)
        self.assertIn("Like not found", unlike_response.get_data(as_text=True))

    def test_unlike_post_with_invalid_data(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Like post
        post_id = post_response.get_json()["post"]["id"]
        self.create_like("1", post_id, None, "1")

        # Unlike post with invalid data
        unlike_response = self.remove_like("1", post_id, None, None)

        # Assert the response
        self.assertEqual(unlike_response.status_code, 400)
        self.assertIn("User ID is required", unlike_response.get_data(as_text=True))

    def test_unlike_post_that_is_not_liked(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Unlike post that is not liked
        post_id = post_response.get_json()["post"]["id"]
        unlike_response = self.remove_like("1", post_id, None, "1")

        # Assert the response
        self.assertEqual(unlike_response.status_code, 404)
        self.assertIn("Like not found", unlike_response.get_data(as_text=True))

    def test_like_comment(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Create comment
        post_id = post_response.get_json()["post"]["id"]
        comment_data = {"content": "This is a test comment", "user_id": "1"}
        comment_response = self.create_comment("1", post_id, comment_data)

        # Like comment
        comment_id = comment_response.get_json()["comment"]["id"]
        like_response = self.create_like("1", None, comment_id, "1")

        # Assert the response
        self.assertEqual(like_response.status_code, 200)
        self.assertIn(
            "Comment liked successfully", like_response.get_data(as_text=True)
        )

        # Like comment again (should return 200 because the comment is already liked)
        like_response = self.create_like("1", None, comment_id, "1")
        self.assertEqual(like_response.status_code, 200)

    def test_like_comment_that_does_not_exist(self):
        # Like comment that does not exist
        like_response = self.create_like("1", None, str(uuid.uuid4()), "1")

        # Assert the response
        self.assertEqual(like_response.status_code, 404)
        self.assertIn("Comment not found", like_response.get_data(as_text=True))

    def test_like_comment_with_invalid_data(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Create comment
        post_id = post_response.get_json()["post"]["id"]
        comment_data = {"content": "This is a test comment", "user_id": "1"}
        comment_response = self.create_comment("1", post_id, comment_data)

        # Like comment
        comment_id = comment_response.get_json()["comment"]["id"]
        like_response = self.create_like("1", None, comment_id, None)

        # Assert the response
        self.assertEqual(like_response.status_code, 400)
        self.assertIn("User ID is required", like_response.get_data(as_text=True))

    def test_unlike_comment(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Create comment
        post_id = post_response.get_json()["post"]["id"]
        comment_data = {"content": "This is a test comment", "user_id": "1"}
        comment_response = self.create_comment("1", post_id, comment_data)

        # Like comment
        comment_id = comment_response.get_json()["comment"]["id"]
        like_response = self.create_like("1", None, comment_id, "1")

        # Assert the response
        self.assertEqual(like_response.status_code, 200)
        self.assertIn(
            "Comment liked successfully", like_response.get_data(as_text=True)
        )

        # Unlike comment
        unlike_response = self.remove_like("1", None, comment_id, "1")

        # Assert the response
        self.assertEqual(unlike_response.status_code, 200)
        self.assertIn(
            "Comment unliked successfully", unlike_response.get_data(as_text=True)
        )

    def test_unlike_non_existing_comment(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)
        post_id = post_response.get_json()["post"]["id"]

        # Unlike non-existing comment
        unlike_response = self.remove_like("1", None, str(uuid.uuid4()), "1")

        # Assert the response
        self.assertEqual(unlike_response.status_code, 404)
        self.assertIn("Like not found", unlike_response.get_data(as_text=True))

    def test_unlike_comment_that_is_not_liked(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Create comment
        post_id = post_response.get_json()["post"]["id"]
        comment_data = {"content": "This is a test comment", "user_id": "1"}
        comment_response = self.create_comment("1", post_id, comment_data)

        # Unlike comment that is not liked
        comment_id = comment_response.get_json()["comment"]["id"]
        unlike_response = self.remove_like("1", None, comment_id, "1")

        # Assert the response
        self.assertEqual(unlike_response.status_code, 404)
        self.assertIn("Like not found", unlike_response.get_data(as_text=True))

    def test_unlike_comment_with_invalid_data(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Create comment
        post_id = post_response.get_json()["post"]["id"]
        comment_data = {"content": "This is a test comment", "user_id": "1"}
        comment_response = self.create_comment("1", post_id, comment_data)

        # Like comment
        comment_id = comment_response.get_json()["comment"]["id"]
        self.create_like("1", None, comment_id, "1")

        # Unlike comment with invalid data
        unlike_response = self.remove_like("1", None, comment_id, None)

        # Assert the response
        self.assertEqual(unlike_response.status_code, 400)
        self.assertIn("User ID is required", unlike_response.get_data(as_text=True))

    def test_get_post_likes(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Like post
        post_id = post_response.get_json()["post"]["id"]
        for i in range(5):
            self.create_like("1", post_id, None, str(uuid.uuid4()))

        # Get post likes
        likes_response = self.app.get(f"/api/community/1/post/{post_id}/likes")

        # Assert the response
        self.assertEqual(likes_response.status_code, 200)
        self.assertIn("likes", likes_response.get_json())
        self.assertEqual(len(likes_response.get_json()["likes"]), 5)

    def test_get_comment_likes(self):
        # Create post
        post_data = {
            "title": "Lets like this post",
            "content": "This is a test post",
            "author": "1",
        }
        post_response = self.create_post("1", post_data)

        # Create comment
        post_id = post_response.get_json()["post"]["id"]
        comment_data = {"content": "This is a test comment", "user_id": "1"}
        comment_response = self.create_comment("1", post_id, comment_data)

        # Like comment
        comment_id = comment_response.get_json()["comment"]["id"]
        for i in range(5):
            self.create_like("1", None, comment_id, str(uuid.uuid4()))

        # Get comment likes
        likes_response = self.app.get(
            f"/api/community/1/post/{post_id}/comment/{comment_id}/likes"
        )

        # Assert the response
        self.assertEqual(likes_response.status_code, 200)
        self.assertIn("likes", likes_response.get_json())
        self.assertEqual(len(likes_response.get_json()["likes"]), 5)

    def test_validate_like(self):
        from src.app.business.LikeService import validate_like

        # Validate like with no IDs
        with self.assertRaises(ValueError) as context:
            validate_like(None, None, "1")
        self.assertEqual(str(context.exception), "Post ID or Comment ID is required")

        # Validate like with both IDs
        with self.assertRaises(ValueError) as context:
            validate_like("1", "1", "1")
        self.assertEqual(
            str(context.exception), "Only one of Post ID or Comment ID is allowed"
        )

        # Validate like with no user ID
        with self.assertRaises(ValueError) as context:
            validate_like("1", None, None)
        self.assertEqual(str(context.exception), "User ID is required")

        # Validate like with no user ID
        with self.assertRaises(ValueError) as context:
            validate_like(None, "1", None)
        self.assertEqual(str(context.exception), "User ID is required")

        # Validate like with all IDs
        self.assertIsNone(validate_like("1", None, "1"))
        self.assertIsNone(validate_like(None, "1", "1"))

    def test_create_like_with_no_ids(self):
        # Like with no IDs
        like_response = self.create_like(None, None, None, "1")

        # Assert the response
        self.assertEqual(like_response, None)

    def test_remove_like_with_no_ids(self):
        # Remove like with no IDs
        remove_response = self.remove_like(None, None, None, "1")

        # Assert the response
        self.assertEqual(remove_response, None)

    def test_get_post_likes_for_non_existing_post(self):
        # Get likes for non-existing post
        likes_response = self.app.get(
            f"/api/community/1/post/{str(uuid.uuid4())}/likes"
        )

        # Assert the response
        self.assertEqual(likes_response.status_code, 404)
        self.assertIn("Post not found", likes_response.get_data(as_text=True))

    def test_get_comment_likes_for_non_existing_comment(self):
        # Get likes for non-existing comment
        likes_response = self.app.get(
            f"/api/community/1/post/1/comment/{str(uuid.uuid4())}/likes"
        )

        # Assert the response
        self.assertEqual(likes_response.status_code, 404)
        self.assertIn("Comment not found", likes_response.get_data(as_text=True))
