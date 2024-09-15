import unittest
from src.app import app


class BaseTest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def create_post(self, community_id, post_data):
        """
        Helper method to create a post
        :param community_id: str ID of the community
        :param post_data: request data for the post
        :return: created post response
        """
        return self.app.post(f'/api/community/{community_id}/post', json=post_data)

    def create_comment(self, community_id, post_id, comment_data):
        """
        Helper method to create a comment
        :param community_id: str ID of the community
        :param post_id: str ID of the post
        :param comment_data: request data for the comment
        :return: created comment response
        """
        return self.app.post(f'/api/community/{community_id}/post/{post_id}/comment', json=comment_data)

    def create_community(self, community_data):
        """
        Helper method to create a community
        :param community_data: request data for the community
        :return: created community response
        """
        return self.app.post('/api/community/create', json=community_data)