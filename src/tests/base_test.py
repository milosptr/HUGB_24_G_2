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
