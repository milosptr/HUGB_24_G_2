import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.app import app  # Import your Flask app here
from src.app.business.MatchService import MatchService
from src.app.business.DataService import DataService
from src.app.models.Match import Match
from src.tests.base_test import BaseTest


class TestMatchService(BaseTest):
    def setUp(self):
        """Set up the test client and initialize the state."""
        super().setUp()
        self.authenticate_moderator()

    def tearDown(self):
        """Clean up after each test."""
        self.clean_up_matches()

    def clean_up_matches(self):
        """Clear existing matches before each test."""
        matches = DataService.load(Match)
        for match in matches:
            DataService.delete_by_id(Match, match.id)

    def test_find_potential_matches_success(self):
        """Test finding potential matches successfully."""
        user_id = 1
        target_id = 2
        MatchService.swipe_right(user_id, target_id)  # Create a match
        response = self.app.get(f"/api/matches/{user_id}")
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.get_json()["matches"], list)

    def test_find_potential_matches_no_users(self):
        """Test finding no potential matches."""
        user_id = 9999
        response = self.app.get(f"/api/matches/{user_id}")
        self.assertEqual(response.status_code, 404)

    def test_swipe_right_success(self):
        """Test successfully swiping right."""
        user_id = 1
        target_id = 2
        response = self.app.post(f"/api/matches/{user_id}/swipe-right/{target_id}")
        self.assertEqual(response.status_code, 200)

    def test_swipe_right_already_matched(self):
        """Test swiping right on a user already matched."""
        user_id = 1
        target_id = 2
        MatchService.swipe_right(user_id, target_id)  # First swipe
        response = self.app.post(f"/api/matches/{user_id}/swipe-right/{target_id}")
        self.assertEqual(response.status_code, 400)

    def test_swipe_left_success(self):
        """Test successfully swiping left."""
        user_id = 1
        target_id = 2
        MatchService.swipe_right(user_id, target_id)  # First swipe right
        response = self.app.post(f"/api/matches/{user_id}/swipe-left/{target_id}")
        self.assertEqual(response.status_code, 200)

    def test_check_if_matched_success(self):
        """Test successfully checking if two users have matched."""
        user_id = 1
        target_id = 2
        MatchService.swipe_right(user_id, target_id)
        MatchService.swipe_right(target_id, user_id)  # Simulate both swiping right
        response = self.app.get(f"/api/matches/{user_id}/check/{target_id}")
        self.assertEqual(response.status_code, 200)

    def test_check_if_matched_not_found(self):
        """Test when no match is found between two users."""
        user_id = 1
        target_id = 9999
        response = self.app.get(f"/api/matches/{user_id}/check/{target_id}")
        self.assertEqual(response.status_code, 404)
    
    def test_get_match_list_success(self):
        """Test successfully retrieving the match list."""
        user_id = 1
        target_id = 2
        MatchService.swipe_right(user_id, target_id)  # Create a match
        response = self.app.get(f"/api/matches/{user_id}/list")
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.get_json()["matches"], list)

    def test_block_match_success(self):
        """Test successfully blocking a match."""
        user_id = 1
        target_id = 2
        MatchService.swipe_right(user_id, target_id)  # Create a match
        response = self.app.post(f"/api/matches/{user_id}/block/{target_id}")
        self.assertEqual(response.status_code, 200)

    def test_remove_match_success(self):
        """Test successfully removing a match."""
        user_id = 1
        target_id = 2
        MatchService.swipe_right(user_id, target_id)  # Create a match
        response = self.app.delete(f"/api/matches/{user_id}/remove/{target_id}")
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
