import math
import random
import unittest
import uuid

from src.app import app


class BaseTest(unittest.TestCase):
    def setUp(self):
        self.clean_up()
        self.app = app.test_client()
        self.app.testing = True

    def authenticate_moderator(self):
        """
        Helper method to authenticate a moderator
        :return: token for the authenticated moderator
        """
        from src.app.models.User import UserType

        moderator = self.register_user(
            {"user_type": UserType.MODERATOR.value}
        ).get_json()["user"]

        # Authenticate the moderator
        self.app.post(
            "/api/users/login",
            json={"email": moderator["email"], "password": "strongpassword123"},
        )

    def create_post(self, community_id, post_data):
        """
        Helper method to create a post
        :param community_id: str ID of the community
        :param post_data: request data for the post
        :return: created post response
        """
        return self.app.post(f"/api/community/{community_id}/post", json=post_data)

    def create_comment(self, community_id, post_id, comment_data):
        """
        Helper method to create a comment
        :param community_id: str ID of the community
        :param post_id: str ID of the post
        :param comment_data: request data for the comment
        :return: created comment response
        """
        return self.app.post(
            f"/api/community/{community_id}/post/{post_id}/comment", json=comment_data
        )

    def create_community(self, community_data):
        """
        Helper method to create a community
        :param community_data: request data for the community
        :return: created community response
        """
        return self.app.post("/api/community/create", json=community_data)

    def create_like(
        self,
        community_id: str,
        post_id: str or None,
        comment_id: str or None,
        user_id: str,
    ):
        """
        Helper method to create a like
        :param community_id: str ID of the community
        :param post_id: str ID of the post
        :param comment_id: str ID of the comment
        :param user_id: str ID of the user
        :return: created like response
        """
        if post_id:
            return self.app.post(
                f"/api/community/{community_id}/post/{post_id}/like",
                json={"user_id": user_id},
            )
        if comment_id:
            return self.app.post(
                f"/api/community/{community_id}/post/{post_id}/comment/{comment_id}/like",
                json={"user_id": user_id},
            )
        return None

    def remove_like(
        self,
        community_id: str,
        post_id: str or None,
        comment_id: str or None,
        user_id: str,
    ):
        """
        Helper method to remove a like
        :param community_id: str ID of the community
        :param post_id: str ID of the post
        :param comment_id: str ID of the comment
        :param user_id: str ID of the user
        :return: removed like response
        """
        if post_id:
            return self.app.post(
                f"/api/community/{community_id}/post/{post_id}/unlike",
                json={"user_id": user_id},
            )
        if comment_id:
            return self.app.post(
                f"/api/community/{community_id}/post/{post_id}/comment/{comment_id}/unlike",
                json={"user_id": user_id},
            )
        return None

    def post_message(self, chat_id: str, sender_id: uuid, receiver_id: uuid, id: str = None):
        """
        Helper method to post a message to a chat, by it's chat id
        :param chat_id: str ID of the chat that we want to post the message to
        """

        json_obj = {
            "sender_id": sender_id,
            "receiver_id": receiver_id,
            "content": "Hello, friend!",
            "id": id,
        }
        return self.app.post(f"/api/chat/{chat_id}/messages", json=json_obj)

    def register_user(self, user_data: dict or None = None):
        """
        Helper method to register a user
        :param user_data: request data for the user
        :return: registered user response
        """
        default_data = {
            "username": f"john_doe_{uuid.uuid4()}",
            "email": f"test_{uuid.uuid4()}@example.com",
            "password": "strongpassword123",
            "age": math.floor(
                18 + (65 - 18) * random.random()
            ),  # Random age between 18 and 65 (inclusive
            "country": "USA",
            "town": "New York",
            "zip_code": "10001",
            "tags": ["tech", "gaming"],
            "latitude": 0,
            "longitude": 0 
        }


        # Merge the default data with the user data
        if user_data:
            default_data = {**default_data, **user_data}

        return self.app.post("/api/users/register", json=default_data)

    def clean_up(self):
        """
        Helper method to clean up the database
        """
        from src.app.business.DataService import DataService
        from src.app.models import (
            User,
            Community,
            Post,
            Comment,
            Like,
            Chat,
            Message,
            Match,
        )

        # Clean up all the data
        DataService.delete_all(User.User)
        DataService.delete_all(Community.Community)
        DataService.delete_all(Post.Post)
        DataService.delete_all(Comment.Comment)
        DataService.delete_all(Like.Like)
        DataService.delete_all(Chat.Chat)
        DataService.delete_all(Message.Message)
        DataService.delete_all(Match.Match)
