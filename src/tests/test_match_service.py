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

    # Example of how we could find potential matches using the 'radius' with GeoApify
    def test_find_potential_matches_within_radius(self):
        """Test finding potential matches that are within a 50km radius successfully."""
        user = self.register_user()

        self.assertEqual(user.status_code, 201) # Ensure we were successful

        user_id = user.get_json()["user"]["id"]
        user_email = user.get_json()["user"]["email"]

        # Authenticate the user
        self.app.post(
            "/api/users/login",
            json={"email": user_email, "password": "strongpassword123"},
        )
        # Set coordinates on the user profile
        user_object = user.get_json()
        user_country = user_object["user"]["country"]
        user_postal_code = user_object["user"]["zip"]

        user_country_postal = {
            "country": user_country,
            "zip": user_postal_code
        }

        # Collect the data from the geo api
        geometry_response = self.app.get("/api/geo/coordinates", json=user_country_postal)
        self.assertEqual(geometry_response.status_code, 200) # Test if the response was successful

        updated_user_data = {
            "latitude": geometry_response.get_json()['coordinates']['latitude'], 
            "longitude": geometry_response.get_json()['coordinates']["longitude"]
        }

        # Update the user profile
        update_response = self.app.put(f"/api/users/{user_id}", json=updated_user_data)
        # Finally ensure the update was successful
        self.assertEqual(update_response.status_code, 200)

        # Now create a couple of users using the same latitude and longitude for easy comparison
        for _ in range(0, 5):
            creation_response = self.register_user(updated_user_data)
            self.assertEqual(creation_response.status_code, 201)

        radius_response = self.app.get(f"/api/users/{user_id}/radius")
        self.assertEqual(radius_response.status_code, 200)

        users_within_data = radius_response.get_json()['users']
        # Assert that there are 5 users within the radius
        self.assertEqual(len(users_within_data), 5)
        # Optionally, check each user has the expected latitude and longitude
        for user_within_data in users_within_data:
            self.assertEqual(user_within_data['latitude'], updated_user_data['latitude'])
            self.assertEqual(user_within_data['longitude'], updated_user_data['longitude'])
            MatchService.swipe_right(user_id, user_within_data['id'])  # Create a match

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
