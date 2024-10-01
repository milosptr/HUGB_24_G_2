import uuid
from datetime import datetime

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
        sender_id = str(uuid.uuid4())
        receiver_id = str(uuid.uuid4())

        # Act
        response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Chat", data)
        self.assertEqual(data["Chat"]["user_id1"], sender_id)
        self.assertEqual(data["Chat"]["user_id2"], receiver_id)

    def test_create_chat_exists_fail(self):
        """Test creating a chat that already exists"""
        # Arrange
        sender_id = "20f5a4d5-70d2-4e37-961e-91792d1f283a"
        receiver_id = "5587f4c0-0cd3-455e-9602-054b87d93824"

        # Act
        response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")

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
        receiver_id = "5587f4c0-0cd3-455e-9602-054b87d93824"

        # Act
        response = self.app.post(f"/api/{sender_id}/chat/{receiver_id}")

        # Assert
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn("error", data)

    def test_create_chat_same_id_fail(self):
        """Test creating a chat with the same uuid"""
        # Arrange
        sender_id = "20f5a4d5-70d2-4e37-961e-91792d1f283a"
        receiver_id = "20f5a4d5-70d2-4e37-961e-91792d1f283a"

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
        chat_id = "7e6d0a8e-352e-46bd-9b00-ffcb667de016"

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
        chat_id = "7e6d0a8e-352e-46bd-9b00-ffcb667de016"
        message_id = "4dfbad35-799d-4109-8156-4c07420b8af8"
        # Act
        response = self.post_message(chat_id, message_id)

        # Comparison data
        sender_id = "20f5a4d5-70d2-4e37-961e-91792d1f283a"
        receiver_id = "5587f4c0-0cd3-455e-9602-054b87d93824"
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
        chat_id = str(uuid.uuid4())

        # Act
        response = self.post_message(chat_id)

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], f"A chat by id {chat_id} was not found.")

    def test_get_messages_successfully(self):
        """Test getting all messages from a chat successfully"""
        # Arrange
        chat_id = "7e6d0a8e-352e-46bd-9b00-ffcb667de016"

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
        chat_id = "7e6d0a8e-352e-46bd-9b00-ffcb667de016"
        user_id = "5587f4c0-0cd3-455e-9602-054b87d93824"
        date_format = "%a, %d %b %Y %H:%M:%S %Z"

        # Act
        response = self.app.get(f"/api/chat/{chat_id}/{user_id}/messages/seen")

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Messages", data)
        for message in data["Messages"]:
            self.assertEqual(
                message.get("chat_id"), chat_id
            )  # Should all be in the same chat
            self.assertEqual(
                message.get("receiver_id"), user_id
            )  # Should all be received from this user_id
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
        user_id = "5587f4c0-0cd3-455e-9602-054b87d93824"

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
        chat_id = "7e6d0a8e-352e-46bd-9b00-ffcb667de016"
        user_id = str(uuid.uuid4())

        # Act
        response = self.app.get(f"/api/chat/{chat_id}/{user_id}/messages/seen")

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "User id was not found in the message.")

    def test_patch_message_successfully(self):
        """Test patching a message by id from a chat and
        change the content of the message succesfully"""
        # Arrange
        mock_data = {
            "id": "b87c0bbb-6db9-4b9c-97da-8584c7e151cc",
            "sender_id": "20f5a4d5-70d2-4e37-961e-91792d1f283a",
            "receiver_id": "5587f4c0-0cd3-455e-9602-054b87d93824",
            "chat_id": "7e6d0a8e-352e-46bd-9b00-ffcb667de016",
            "sent_at": "2024-09-22 20:42:32.790788",
            "seen_at": None,
            "created_at": "2024-09-22 20:42:32.790793",
            "updated_at": None,
        }
        json_obj = {
            "content": "Hello, my best friend!",
        }

        # Act
        response = self.app.patch(
            f"/api/chat/{mock_data['chat_id']}/message/{mock_data['id']}", json=json_obj
        )

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Message", data)
        self.assertEqual(data["Message"]["chat_id"], mock_data["chat_id"])
        self.assertEqual(data["Message"]["id"], mock_data["id"])
        self.assertEqual(json_obj["content"], data["Message"]["content"])
        self.assertEqual(data["Message"]["sender_id"], mock_data["sender_id"])
        self.assertEqual(data["Message"]["receiver_id"], mock_data["receiver_id"])

    def test_patch_message_invalid_message_id_fail(self):
        """Test patching a message by id from a chat and
        change the content of the message with an invalid message id"""
        # Arrange
        mock_data = {
            "id": str(uuid.uuid4()),
            "sender_id": "20f5a4d5-70d2-4e37-961e-91792d1f283a",
            "receiver_id": "5587f4c0-0cd3-455e-9602-054b87d93824",
            "chat_id": "7e6d0a8e-352e-46bd-9b00-ffcb667de016",
            "sent_at": "2024-09-22 20:42:32.790788",
            "seen_at": None,
            "created_at": "2024-09-22 20:42:32.790793",
            "updated_at": None,
        }
        json_obj = {
            "content": "Hello, my best friend!",
        }

        # Act
        response = self.app.patch(
            f"/api/chat/{mock_data['chat_id']}/message/{mock_data['id']}", json=json_obj
        )

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "Message not found.")

    def test_delete_message_successfully(self):
        """Test deleting a message by the chat and message id successfully"""

        # Arrange
        mock_data = {
            "id": "4dfbad35-799d-4109-8156-4c07420b8af8",
            "content": "Hello, friend!",
            "sender_id": "20f5a4d5-70d2-4e37-961e-91792d1f283a",
            "receiver_id": "5587f4c0-0cd3-455e-9602-054b87d93824",
            "chat_id": "7e6d0a8e-352e-46bd-9b00-ffcb667de016",
            "sent_at": "2024-09-24 20:17:19.888321",
            "seen_at": None,
            "created_at": "seen_at2024-09-24 20:17:19.888322",
            "updated_at": "2024-09-24 20:17:19.888380",
        }

        # Act
        response = self.app.delete(
            f"/api/chat/{mock_data['chat_id']}/message/{mock_data['id']}"
        )

        # Assert
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("Message", data)
        self.assertEqual(data["Message"]["chat_id"], mock_data["chat_id"])
        self.assertEqual(data["Message"]["id"], mock_data["id"])
        self.assertEqual(data["Message"]["content"], mock_data["content"])
        self.assertEqual(data["Message"]["sender_id"], mock_data["sender_id"])
        self.assertEqual(data["Message"]["receiver_id"], mock_data["receiver_id"])

    def test_delete_message_invalid_message_id_fail(self):
        """Test deleting a message with an invalid message id"""
        # Arrange
        mock_data = {
            "id": str(uuid.uuid4()),
            "content": "Hello, friend!",
            "sender_id": "20f5a4d5-70d2-4e37-961e-91792d1f283a",
            "receiver_id": "5587f4c0-0cd3-455e-9602-054b87d93824",
            "chat_id": "7e6d0a8e-352e-46bd-9b00-ffcb667de016",
            "sent_at": "2024-09-24 20:17:19.888321",
            "seen_at": None,
            "created_at": "seen_at2024-09-24 20:17:19.888322",
            "updated_at": "2024-09-24 20:17:19.888380",
        }

        # Act
        response = self.app.delete(
            f"/api/chat/{mock_data['chat_id']}/message/{mock_data['id']}"
        )

        # Assert
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "Message not found.")
