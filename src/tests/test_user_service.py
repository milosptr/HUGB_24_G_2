import unittest
import uuid
from src.tests.base_test import BaseTest


class TestUserService(BaseTest):
    def setUp(self):
        """Cleanup the data before each test."""
        super().setUp()

    def test_get_user_by_id_exception(self):
        """Test getting a user by ID that does not exist."""
        from src.app.business.UserService import UserService
        from src.app.exceptions.UserNotFoundException import UserNotFoundException

        with self.assertRaises(UserNotFoundException):
            UserService.get_user_by_id(str(uuid.uuid4()))

    def test_hashing_password(self):
        """Test password hashing using the UserService."""
        from src.app.business.UserService import UserService

        password = "password123"
        hashed_password = UserService.hash_password(password)
        self.assertTrue(hashed_password.startswith("$2b$"))
        self.assertNotEqual(password, hashed_password)
        self.assertTrue(UserService.verify_password(password, hashed_password))

    def test_register_user_success(self):
        """Test successful registration of a new user via the API."""
        response = self.register_user()

        self.assertEqual(response.status_code, 201)
        self.assertIn("User registered successfully", response.get_data(as_text=True))

    def test_register_user_missing_fields(self):
        """Test registration of a user with missing fields."""
        # Missing username
        response = self.register_user({"username": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Username is required",
            response.get_data(as_text=True),
        )

        # Missing email
        response = self.register_user({"email": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Email is required",
            response.get_data(as_text=True),
        )

        # Missing password
        response = self.register_user({"password": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Password is required",
            response.get_data(as_text=True),
        )

        # Missing age
        response = self.register_user({"age": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Age is required",
            response.get_data(as_text=True),
        )

        # Missing town
        response = self.register_user({"town": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Town is required",
            response.get_data(as_text=True),
        )

        # Missing country
        response = self.register_user({"country": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Country is required",
            response.get_data(as_text=True),
        )

        # Missing zip
        response = self.register_user({"zip_code": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "IP code is required.",
            response.get_data(as_text=True),
        )

    def test_user_with_email_already_exists(self):
        """Test registration of a user with an email that already exists."""
        response = self.register_user()
        user_email = response.get_json()["user"]["email"]

        response = self.register_user({"email": user_email})

        self.assertEqual(response.status_code, 422)
        self.assertIn(
            f"User with email {user_email} already exists",
            response.get_data(as_text=True),
        )

    def test_authenticate_user_success(self):
        """Test successful authentication of a user via the API."""
        response = self.register_user({"password": "password123"})
        user_email = response.get_json()["user"]["email"]

        login_data = {"email": user_email, "password": "password123"}
        response = self.app.post("/api/users/login", json=login_data)

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "User authenticated successfully", response.get_data(as_text=True)
        )

    def test_update_user_success(self):
        """Test successful user profile update via the API."""
        from src.app.business.UserService import UserService

        response = self.register_user({"password": "strongpassword123"})
        user_id = response.get_json()["user"]["id"]
        user_email = response.get_json()["user"]["email"]

        # Authenticate the user
        self.app.post(
            "/api/users/login",
            json={"email": user_email, "password": "strongpassword123"},
        )

        # Update the user's profile age and town
        updated_data = {"age": 123, "town": "Reykjavik", "country": "Iceland"}
        response = self.app.put(f"/api/users/{user_id}", json=updated_data)

        self.assertEqual(response.status_code, 200)
        self.assertIn("User updated successfully", response.get_data(as_text=True))

        # Sending in the password shouldn't update the password
        updated_data = {"age": 123, "password": "newpassword1234"}
        response = self.app.put(f"/api/users/{user_id}", json=updated_data)

        user = UserService.get_user_by_id(user_id)
        self.assertEqual(response.status_code, 200)
        self.assertIn("User updated successfully", response.get_data(as_text=True))
        self.assertTrue(UserService.verify_password("strongpassword123", user.password))

    def test_update_non_existing_user(self):
        """Test updating a user that does not exist."""
        response = self.register_user({"password": "strongpassword123"})
        user_email = response.get_json()["user"]["email"]

        # Authenticate the user
        self.app.post(
            "/api/users/login",
            json={"email": user_email, "password": "strongpassword123"},
        )

        # non-existing user
        uid = str(uuid.uuid4())
        response = self.app.put(f"/api/users/{uid}", json={})
        self.assertEqual(response.status_code, 404)
        self.assertIn(f"User with id {uid} not found", response.get_data(as_text=True))

    def test_change_user_password(self):
        """Test successful change of user password"""
        # Register a new user
        response = self.register_user({"password": "strongpassword123"})
        user_email = response.get_json()["user"]["email"]

        # Change the user's password
        data = {
            "email": user_email,
            "old_password": "strongpassword123",
            "new_password": "newpassword123",
        }
        response = self.app.post("/api/users/change-password", json=data)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Password changed successfully", response.get_data(as_text=True))

        # Try to authenticate with the old password
        login_data = {"email": user_email, "password": "strongpassword123"}
        response = self.app.post("/api/users/login", json=login_data)
        self.assertEqual(response.status_code, 400)

        # Try to authenticate with the new password
        login_data = {"email": user_email, "password": "newpassword123"}
        response = self.app.post("/api/users/login", json=login_data)
        self.assertEqual(response.status_code, 200)

    def test_changing_password_invalid_fields(self):
        """Test changing password with invalid fields"""
        response = self.register_user()
        user_email = response.get_json()["user"]["email"]

        # Change the user's password with missing fields
        data = {
            "old_password": "strongpassword123",
        }
        response = self.app.post("/api/users/change-password", json=data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Invalid request. Missing required fields.", response.get_data(as_text=True)
        )

        # Change the user's password with missing fields
        data = {
            "new_password": "newpassword123",
        }
        response = self.app.post("/api/users/change-password", json=data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Invalid request. Missing required fields.", response.get_data(as_text=True)
        )

        # Invalid old password
        data = {
            "email": user_email,
            "old_password": "wrongpassword",
            "new_password": "newpassword123",
        }
        response = self.app.post("/api/users/change-password", json=data)
        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid old password.", response.get_data(as_text=True))

        # User not found
        data = {
            "email": f"{uuid.uuid4()}@example.com",
            "old_password": "strongpassword123",
            "new_password": "newpassword123",
        }
        response = self.app.post("/api/users/change-password", json=data)
        self.assertEqual(response.status_code, 404)
        self.assertIn("User not found.", response.get_data(as_text=True))

    def test_delete_user_success_as_moderator(self):
        """Test successful deletion of a user as a moderator via the API."""
        from src.app.models.User import UserType

        moderator = self.register_user(
            {"user_type": UserType.MODERATOR.value}
        ).get_json()["user"]

        # Authenticate the moderator
        self.app.post(
            "/api/users/login",
            json={"email": moderator["email"], "password": "strongpassword123"},
        )

        response = self.register_user()
        user_id = response.get_json()["user"]["id"]

        response = self.app.delete(f"/api/users/{user_id}")

        self.assertEqual(response.status_code, 200)
        self.assertIn("User deleted successfully", response.get_data(as_text=True))

    def test_delete_your_account(self):
        """Test successful deletion of a user's own account via the API."""
        user = self.register_user()
        user_id = user.get_json()["user"]["id"]
        user_email = user.get_json()["user"]["email"]

        # Authenticate the moderator
        self.app.post(
            "/api/users/login",
            json={"email": user_email, "password": "strongpassword123"},
        )

        response = self.app.delete(f"/api/users/{user_id}")

        self.assertEqual(response.status_code, 200)
        self.assertIn("User deleted successfully", response.get_data(as_text=True))

    def test_delete_user_as_random_user(self):
        """Test deleting a user as a random user. Should result in not authorized 403."""
        random_user = self.register_user().get_json()["user"]

        user = self.register_user()
        user_id = user.get_json()["user"]["id"]

        # Authenticate the moderator
        self.app.post(
            "/api/users/login",
            json={"email": random_user["email"], "password": "strongpassword123"},
        )

        response = self.app.delete(f"/api/users/{user_id}")

        self.assertEqual(response.status_code, 403)
        self.assertIn(
            "You are not authorized to delete this user.",
            response.get_data(as_text=True),
        )

    def test_delete_non_existing_user_as_moderator(self):
        """Test deleting a user that does not exist."""
        from src.app.models.User import UserType

        moderator = self.register_user(
            {"user_type": UserType.MODERATOR.value}
        ).get_json()["user"]

        # Authenticate the moderator
        self.app.post(
            "/api/users/login",
            json={"email": moderator["email"], "password": "strongpassword123"},
        )

        uid = str(uuid.uuid4())
        response = self.app.delete(f"/api/users/{uid}")
        self.assertEqual(response.status_code, 404)
        self.assertIn(f"User with id {uid} not found.", response.get_data(as_text=True))

    def test_authenticate_user_incorrect_password(self):
        """Test authentication of a user with incorrect password."""
        response = self.register_user()
        user_email = response.get_json()["user"]["email"]

        # Try to authenticate with the wrong password
        login_data = {"email": user_email, "password": "wrongpassword"}
        response = self.app.post("/api/users/login", json=login_data)

        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid email or password", response.get_data(as_text=True))

    def test_set_coordinates_user_profile(self):
        """Test by setting the user coordinates on the user profile with update"""
        # Start by creating a user
        new_user_response = self.register_user(
            {
                "country": "Iceland", 
                "zip_code": "201",
                "password": "strongpassword123"
            }
        )
        self.assertEqual(new_user_response.status_code, 201) # Ensure we were successful

        user_id = new_user_response.get_json()["user"]["id"]
        user_email = new_user_response.get_json()["user"]["email"]

        # Authenticate the user
        self.app.post(
            "/api/users/login",
            json={"email": user_email, "password": "strongpassword123"},
        )

        user_object = new_user_response.get_json()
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
        response_data = update_response.get_json()
        self.assertEqual(update_response.status_code, 200)
        self.assertEqual(updated_user_data['latitude'], response_data['user']['latitude'])
        self.assertEqual(updated_user_data['longitude'], response_data['user']['longitude'])

    def test_get_users_within_radius(self):
        """Test by getting all users within a 50km radius of a given user"""
        # Start by creating a new user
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

if __name__ == "__main__":  # pragma: no cover
    unittest.main()
