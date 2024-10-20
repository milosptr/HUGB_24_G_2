import uuid
from datetime import datetime
from src.app.business.MatchService import MatchService

from src.tests.base_test import BaseTest


class TestChatService(BaseTest):
    """Unit tests for the chat service"""

    def setUp(self):
        """Set up the test client and test data for the tests"""
        super().setUp()
        self.authenticate_moderator()

    def test_create_chat_successfully(self):
        """Test creating a chat successfully"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Act
        response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Chat", data)
        self.assertEqual(data["Chat"]["user_id1"], sender_id)
        self.assertEqual(data["Chat"]["user_id2"], receiver_id)

    def test_create_chat_not_matched_fail(self):
        """Test creating a chat between users that are not matched"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Act
        # Try to create a chat between users that are NOT matched
        response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")

        # Assert
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(
            data["error"], f"Match between {sender_id} and {receiver_id} not found."
        )

    def test_create_chat_exists_fail(self):
        """Test creating a chat that already exists"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Act
        # Create a chat first
        newly_created_chat = self.app.post(
            f"/api/{sender_id}/chat/{receiver_id}"
        ).get_json()

        new_sender_id = newly_created_chat["Chat"]["user_id1"]
        new_receiver_id = newly_created_chat["Chat"]["user_id2"]

        # Try re-creating it afterward
        response = self.app.post(f"/api/{new_sender_id}/chat/{new_receiver_id}")

        # Assert
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(
            data["error"], "A chat between these two users already exists."
        )

    def test_create_chat_invalid_uuid_fail(self):
        """Test creating a chat with an invalid uuid"""
        # Arrange
        sender_id = "1"

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Act
        response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")

        # Assert
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn("error", data)

    def test_create_chat_same_id_fail(self):
        """Test creating a chat with the same uuid"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_id = sender_id  # The same user id for the sender but for the receiver

        # Act
        response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")

        # Assert
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(
            data["error"], "Same user Id was entered twice, must be unique."
        )

    def test_get_chat_successfully(self):
        """Test getting a chat by id successfully"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create a chat and extract the id
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Act
        response = self.app.get(f"/api/chat/{chat_id}")

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Chat", data)
        self.assertEqual(data["Chat"]["id"], chat_id)

    def test_get_chat_not_found_fail(self):
        """Test getting a chat by a chat id that doesn't exist"""
        # Arrange
        chat_id = str(uuid.uuid4())

        # Act
        response = self.app.get(f"/api/chat/{chat_id}")

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], f"A chat by id {chat_id} was not found.")

    def test_post_message_successfully(self):
        """Test posting a message to a chat successfully"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create the chat first
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Act
        response = self.post_message(chat_id, sender_id, receiver_id)

        # Comparison data
        content = "Hello, friend!"

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Message", data)
        self.assertEqual(data["Message"]["sender_id"], sender_id)
        self.assertEqual(data["Message"]["receiver_id"], receiver_id)
        self.assertEqual(data["Message"]["content"], content)

    def test_post_message_invalid_chat_fail(self):
        """Test posting a message to a chat that doesn't exist"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        chat_id = str(uuid.uuid4())  # Create a chat id that doesn't exist already

        # Act
        response = self.post_message(chat_id, sender_id, receiver_id)

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], f"A chat by id {chat_id} was not found.")

    def test_get_messages_successfully(self):
        """Test getting all messages from a chat successfully"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create a chat and extract the id from the response
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Send 10 messages:
        for _ in range(0, 10):
            self.post_message(chat_id, sender_id, receiver_id)

        # Act
        response = self.app.get(f"/api/chat/{chat_id}/messages")

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Messages", data)
        # Check if all messages are indeed from the same chat
        for message in data["Messages"]:
            self.assertEqual(message.get("chat_id"), chat_id)

    def test_get_messages_invalid_chat_id_fail(self):
        """Test getting all the messages from an invalid chat id"""
        # Arrange
        chat_id = str(uuid.uuid4())

        # Act
        response = self.app.get(f"/api/chat/{chat_id}/messages")

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "No messages found in the chat")

    def test_get_messages_seen_successfully(self):
        """Test getting all the messages from a chat and set them to 'seen'"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create the chat first and extract the id
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Send 10 messages:
        for _ in range(0, 10):
            self.post_message(chat_id, sender_id, receiver_id)

        date_format = "%a, %d %b %Y %H:%M:%S %Z"  # Create a date format

        # Act
        response = self.app.get(f"/api/chat/{chat_id}/{receiver_id}/messages/seen")

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Messages", data)
        for message in data["Messages"]:
            self.assertEqual(
                message.get("chat_id"), chat_id
            )  # Should all be in the same chat
            self.assertEqual(
                message.get("receiver_id"), receiver_id
            )  # Should all be received from this receiver_id
            self.assertIsNotNone(
                message.get("seen_at"), "Seen should be set to not None."
            )
            seen_datetime = datetime.strptime(message.get("seen_at"), date_format)
            self.assertIsInstance(
                seen_datetime,
                datetime,
                "The 'seen' attribute should be a datetime object",
            )

    def test_get_messages_seen_invalid_chat_id_fail(self):
        """Test getting all the messages seen from an invalid chat id"""
        # Arrange
        chat_id = str(uuid.uuid4())

        user_response = self.register_user()  # Create a new user
        user_id = user_response.get_json()["user"][
            "id"
        ]  # extract the user id from the response

        # Act
        response = self.app.get(f"/api/chat/{chat_id}/{user_id}/messages/seen")

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "No messages found in the chat")

    def test_get_messages_seen_invalid_user_id_fail(self):
        """Test getting all messages seen from an invalid user id"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create the chat first and extract the id
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        user_id = str(uuid.uuid4())

        # Act
        response = self.app.get(f"/api/chat/{chat_id}/{user_id}/messages/seen")

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "No messages found in the chat")

    def test_patch_message_successfully(self):
        """Test patching a message by id from a chat and
        change the content of the message succesfully"""

        # Arrange: dynamically create a chat and message to ensure isolation
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create the chat first and extract the user id
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Create the message to be patched
        message_response = self.post_message(chat_id, sender_id, receiver_id)
        message_id = message_response.get_json()["Message"]["id"]

        # New content to patch
        json_obj = {
            "content": "Hello, my best friend!",
        }

        # Act: patch the message
        response = self.app.patch(
            f"/api/chat/{chat_id}/message/{message_id}", json=json_obj
        )

        # Assert: verify the patch was successful and changes were made
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Message", data)
        self.assertEqual(data["Message"]["chat_id"], chat_id)
        self.assertEqual(data["Message"]["id"], message_id)
        self.assertEqual(json_obj["content"], data["Message"]["content"])
        self.assertEqual(data["Message"]["sender_id"], sender_id)
        self.assertEqual(data["Message"]["receiver_id"], receiver_id)

    def test_patch_message_invalid_message_id_fail(self):
        """Test patching a message by id from a chat and
        change the content of the message with an invalid message id"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create the chat first and extract the user id
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Create the message to be patched
        message_id = str(uuid.uuid4())

        json_obj = {"content": "This is a test update!"}

        # Act
        response = self.app.patch(
            f"/api/chat/{chat_id}/message/{message_id}", json=json_obj
        )

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "No messages found in the chat")

    def test_delete_message_successfully(self):
        """Test deleting a message by the chat and message id successfully"""

        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create the chat first and extract the user id
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Create the message to be patched
        message_response = self.post_message(chat_id, sender_id, receiver_id)
        message_id = message_response.get_json()["Message"]["id"]

        # Act
        response = self.app.delete(f"/api/chat/{chat_id}/message/{message_id}")

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Message", data)
        self.assertEqual(data["Message"]["chat_id"], chat_id)
        self.assertEqual(data["Message"]["id"], message_id)

    def test_delete_message_invalid_message_id_fail(self):
        """Test deleting a message with an invalid message id"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        # Match both users
        MatchService.swipe_right(sender_id, receiver_id)
        MatchService.swipe_right(receiver_id, sender_id)

        # Create the chat first and extract the user id
        chat_response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")
        chat_id = chat_response.get_json()["Chat"]["id"]

        # Create the message to be patched
        message_id = str(uuid.uuid4())

        # Act
        response = self.app.delete(f"/api/chat/{chat_id}/message/{message_id}")

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "No messages found in the chat")

    def test_post_community_chat_successfully(self):
        """Test creating a chat between two community members without having to be matched"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        ## Create a new community ##
        # Generate a unique community name using a UUID
        short_uid = str(uuid.uuid4())[:8]
        unique_name = f"Test Community {short_uid}"
        member_id = str(uuid.uuid4())

        # Define the community data with the unique name
        community_data = {
            "name": unique_name,
            "description": "This is a test community",
            "tags": ["test", "community", "coding"],
            "admins": [member_id],
            "members": [member_id],
        }

        # Send a POST request to the endpoint
        community_response = self.create_community(community_data)
        self.assertEqual(community_response.status_code, 201)

        response_data = community_response.get_json()
        community_id = response_data["community"]["id"]

        # Have both members join the same community
        self.app.put(f"/api/community/{community_id}/member/{sender_id}")
        self.app.put(f"/api/community/{community_id}/member/{receiver_id}")

        # Now get the community again from the CSV with the updated users
        updated_community_data = self.app.get(f"/api/community/{community_id}")
        updated_response_data = updated_community_data.get_json()
        updated_community_id = updated_response_data["id"]

        updated_members = updated_response_data["members"]
        self.assertIn(sender_id, updated_members)
        self.assertIn(receiver_id, updated_members)
        self.assertIn(member_id, updated_members)

        # Act
        response = self.app.post(
            f"/api/{sender_id}/chat/{receiver_id}/community/{updated_community_id}"
        )

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Chat", data)
        self.assertEqual(data["Chat"]["user_id1"], sender_id)
        self.assertEqual(data["Chat"]["user_id2"], receiver_id)

    def test_post_community_chat_id_fail(self):
        """User id is not part of the community"""
        # Arrange
        sender_response = self.register_user()
        self.assertEqual(sender_response.status_code, 201)
        sender_id = sender_response.get_json()["user"]["id"]

        receiver_response = self.register_user()
        self.assertEqual(receiver_response.status_code, 201)
        receiver_id = receiver_response.get_json()["user"]["id"]

        ## Create a new community ##
        # Generate a unique community name using a UUID
        short_uid = str(uuid.uuid4())[:8]
        unique_name = f"Test Community {short_uid}"
        member_id = str(uuid.uuid4())

        # Define the community data with the unique name
        community_data = {
            "name": unique_name,
            "description": "This is a test community",
            "tags": ["test", "community", "coding"],
            "admins": [member_id],
            "members": [member_id],
        }

        # Send a POST request to the endpoint
        community_response = self.create_community(community_data)
        self.assertEqual(community_response.status_code, 201)

        response_data = community_response.get_json()
        community_id = response_data["community"]["id"]

        # Only one user is joined in the community, the other is not
        self.app.put(f"/api/community/{community_id}/member/{sender_id}")

        # Now get the community again from the CSV with the updated users
        updated_community_data = self.app.get(f"/api/community/{community_id}")
        updated_response_data = updated_community_data.get_json()
        updated_community_id = updated_response_data["id"]

        updated_members = updated_response_data["members"]
        self.assertIn(sender_id, updated_members)
        self.assertNotIn(
            receiver_id, updated_members
        )  # receiver_id should not be a member
        self.assertIn(member_id, updated_members)

        # Act
        # Now try to create a chat between the two users
        response = self.app.post(
            f"/api/{sender_id}/chat/{receiver_id}/community/{updated_community_id}"
        )

        # Assert
        self.assertEqual(
            response.status_code, 404
        )  # Now the one user is not found in the community
