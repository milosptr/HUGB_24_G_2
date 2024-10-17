from src.app.models.Message import Message, uuid
from src.app.models.Chat import Chat, List
from src.app.business.DataService import DataService
from src.app.business.MatchService import MatchService
from src.app.business.CommunityService import CommunityService

# Exceptions #
from src.app.exceptions.UserIdNotFoundInMessage import UserIdNotFoundInMessage
from src.app.exceptions.MessageNotFoundException import MessageNotFoundException
from src.app.exceptions.ChatAlreadyExistsException import ChatAlreadyExistsException
from src.app.exceptions.ChatNotFoundException import ChatNotFoundException
from src.app.exceptions.SameUserIdException import SameUserIdException


class ChatService:
    """
    ChatService is a service component responsible for managing chats and messages between users.

    This class provides functionality to create, retrieve, and manage chats between users, including:
    - Creating chats between users who are matched or part of the same community.
    - Validating user IDs and ensuring that chats do not already exist between two users before creation.
    - Retrieving existing chats by their chat ID.
    - Handling messages within chats, including sending, editing, retrieving, and deleting messages.
    - Marking messages as seen by users and validating message data.

    The class relies on static methods for the various operations and includes private methods for
    validating UUIDs, message data, and checking existing chats. It raises appropriate exceptions
    when necessary, such as when a chat or message is not found, when there are validation errors,
    or when duplicate chats are attempted.

    Key Exceptions Raised:
    - SameUserIdException: When trying to create a chat between the same user.
    - ChatAlreadyExistsException: If a chat between two users already exists.
    - ChatNotFoundException: If a chat with a given ID does not exist.
    - MessageNotFoundException: If no messages are found for a given chat.
    - UserIdNotFoundInMessage: If a user ID is not found in a message.

    Attributes:
        None (All methods are static and do not rely on instance attributes).
    """

    @staticmethod
    def create_chat(user_id1: str, user_id2: str) -> Chat:
        """Creates a new chat between two users if they are matched.

        Validates both user IDs and checks if a match exists between the users.
        If a chat between these users already exists, an exception is raised.
        Otherwise, it creates and saves a new chat instance.

        Args:
            user_id1 (str): The ID of the first user.
            user_id2 (str): The ID of the second user.

        Returns:
            Chat: The newly created chat instance.

        Raises:
            SameUserIdException: If both user IDs are the same.
            ChatAlreadyExistsException: If a chat between the two users already exists.
        """
        ChatService.__validate_uuid(user_id1, "user_id1")
        ChatService.__validate_uuid(user_id2, "user_id2")
        if user_id1 == user_id2:
            raise SameUserIdException("Same user Id was entered twice, must be unique.")

        MatchService.check_match(user_id1, user_id2)

        user_id_set = {user_id1, user_id2}

        ChatService.__check_if_chat_exists(user_id_set)

        created_chat = Chat(user_id1, user_id2)

        DataService.save(created_chat)
        return created_chat

    @staticmethod
    def __check_if_chat_exists(user_set: set) -> None:  # pragma: no cover.
        """Private method to verify if a chat already exists between two users.

        Takes a set of user IDs and checks if a chat between those users is already present.
        If a chat is found, raises an exception to prevent duplication.

        Args:
            user_set (set): A set containing two user IDs.

        Raises:
            ChatAlreadyExistsException: If a chat between the given users already exists.
        """
        chats = DataService.load(Chat)

        for chat in chats:
            chat_user_set = {chat.user_id1, chat.user_id2}  # Set of chat user IDs
            if user_set == chat_user_set:
                raise ChatAlreadyExistsException(
                    "A chat between these two users already exists."
                )

    @staticmethod
    def create_community_chat(user_id1: str, user_id2: str, community_id: str) -> Chat:
        """Creates a chat between two members of the same community.

        Validates the user IDs and community ID, ensuring both users are part of the specified community.
        Unlike regular chats, no match is required between the users.

        Args:
            user_id1 (str): The ID of the first user.
            user_id2 (str): The ID of the second user.
            community_id (str): The ID of the community.

        Returns:
            Chat: The newly created community chat instance.

        Raises:
            SameUserIdException: If both user IDs are the same.
            CommunityNotFoundException: If the community or users do not exist.
            ChatAlreadyExistsException: If a chat between the users already exists.
        """
        ChatService.__validate_uuid(user_id1, "user_id1")
        ChatService.__validate_uuid(user_id2, "user_id2")
        ChatService.__validate_uuid(community_id, "community_id")

        if user_id1 == user_id2:
            raise SameUserIdException("Same user Id was entered twice, must be unique.")

        CommunityService.check_if_user_id_in_community(community_id, user_id1)
        CommunityService.check_if_user_id_in_community(community_id, user_id2)

        user_id_set = {user_id1, user_id2}

        ChatService.__check_if_chat_exists(user_id_set)

        created_chat = Chat(user_id1, user_id2)

        DataService.save(created_chat)
        return created_chat

    @staticmethod
    def get_chat(chat_id: str) -> Chat:
        """Retrieves an existing chat by its chat ID.

        Checks if a chat with the specified ID exists. If found, returns the chat instance.
        If not, raises an exception.

        Args:
            chat_id (str): The ID of the chat.

        Returns:
            Chat: The existing chat instance.

        Raises:
            ChatNotFoundException: If no chat is found with the given ID.
        """

        chat = ChatService.__get_chat_by_id(chat_id)
        if chat is None:
            raise ChatNotFoundException(f"A chat by id {chat_id} was not found.")
        return chat

    @staticmethod
    def __get_chat_by_id(chat_id: str) -> dict or None:  # pragma: no cover.
        """Private method to retrieve a chat by its ID.

        Searches for a chat that matches the given chat ID. Returns the chat if found, or None if not.

        Args:
            chat_id (str): The ID of the chat.

        Returns:
            dict: The chat data if found, otherwise None.
        """

        ChatService.__validate_uuid(chat_id, "chat_id")
        chats = DataService.load(Chat)
        for chat in chats:
            if str(chat.id) == chat_id:
                return chat
        return None

    @staticmethod
    def get_messages_by_chat_id_seen(chat_id: str, user_id: str) -> List[Message]:
        """Retrieves all messages from a chat and marks them as seen by a user.

        Fetches the messages associated with a given chat ID and updates the seen status
        for messages received by the specified user.

        Args:
            chat_id (str): The ID of the chat.
            user_id (str): The ID of the user to mark messages as seen.

        Returns:
            List[Message]: A list of messages for the given chat.

        Raises:
            UserIdNotFoundInMessage: If the user ID is not found in the messages.
        """

        messages = ChatService.get_messages_by_chat_id(chat_id)
        ChatService.__validate_uuid(user_id, "user_id")
        ChatService.__validate_user_id_in_messages(messages, user_id)

        for message in messages:
            if str(message.receiver_id) == user_id:
                message.seen()
        return messages

    @staticmethod
    def __validate_user_id_in_messages(
        messages: List[Message], user_id: str
    ) -> None:  # pragma: no cover.
        """Validates if the user ID exists in the given messages.

        Checks whether the specified user is the receiver of any message in the list.
        If the user is not found, raises an exception.

        Args:
            messages (List[Message]): List of messages.
            user_id (str): The user ID to check.

        Raises:
            UserIdNotFoundInMessage: If the user ID is not found in the messages.
        """

        for message in messages:
            if str(message.receiver_id) != user_id:
                raise UserIdNotFoundInMessage("User id was not found in the message.")

    @staticmethod
    def get_messages_by_chat_id(chat_id: str) -> List[Message]:
        """Retrieves all messages from a chat by its chat ID.

        Searches through messages to find those associated with the specified chat ID.

        Args:
            chat_id (str): The ID of the chat.

        Returns:
            List[Message]: A list of messages for the given chat.

        Raises:
            MessageNotFoundException: If no messages are found for the chat.
        """

        ChatService.__validate_uuid(chat_id, "chat_id")
        messages = DataService.load(Message)
        chat_messages: List[Message] = []

        for message in messages:
            if str(message.chat_id) == chat_id:
                chat_messages.append(message)

        if len(chat_messages) > 0:
            return chat_messages

        raise MessageNotFoundException("No messages found in the chat")

    @staticmethod
    def send_message(
        chat_id: str, sender_id: str, receiver_id: str, content: str, id: str = None
    ) -> Message:
        """Sends a message from one user to another within a chat.

        Validates the message data and ensures the chat exists before sending the message.
        Optionally allows a message ID to be specified.

        Args:
            chat_id (str): The ID of the chat.
            sender_id (str): The ID of the user sending the message.
            receiver_id (str): The ID of the user receiving the message.
            content (str): The message content.
            id (str, optional): The ID of the message. Defaults to None.

        Returns:
            Message: The newly created message instance.
        """

        ChatService.__validate_message_data(
            {
                "content": content,
                "sender_id": sender_id,
                "receiver_id": receiver_id,
                "chat_id": chat_id,
            }
        )
        ChatService.get_chat(chat_id)
        sent_message = Message(
            content, sender_id, receiver_id, chat_id, id if id is not None else None
        )
        DataService.save(sent_message)
        return sent_message

    @staticmethod
    def edit_message(chat_id: str, message_id: str, content: str) -> Message:
        """Edits the content of an existing message.

        Retrieves the message by its ID and updates its content. Ensures that the content is valid.

        Args:
            chat_id (str): The ID of the chat.
            message_id (str): The ID of the message to edit.
            content (str): The new content for the message.

        Returns:
            Message: The updated message instance.

        Raises:
            MessageNotFoundException: If the message is not found for editing.
            ValueError: If the new content is invalid (e.g., empty or not a string).
        """

        message = ChatService.__get_message_by_message_id(chat_id, message_id)
        if content is None:
            raise ValueError("The message content body is missing")
        if len(content) == 0:
            raise ValueError("The content body is empty.")
        if not isinstance(content, str):
            raise ValueError("The content is not of type string.")
        message.update(content)
        if DataService.update(message):
            return message
        raise MessageNotFoundException("Message not found for editing.")

    @staticmethod
    def delete_message(chat_id: str, message_id: str) -> Message:
        """Deletes a message from a chat by its message ID.

        Validates the message and removes it from the database.

        Args:
            chat_id (str): The ID of the chat.
            message_id (str): The ID of the message to delete.

        Returns:
            Message: The deleted message instance.

        Raises:
            MessageNotFoundException: If the message is not found for deletion.
        """

        message = ChatService.__get_message_by_message_id(chat_id, message_id)
        if DataService.delete_by_id(Message, message.id):
            return message
        raise MessageNotFoundException("Message not found for deleting.")

    @staticmethod
    def __get_message_by_message_id(
        chat_id: str, message_id: str
    ) -> Message:  # pragma: no cover.
        """Private method to retrieve a message by its ID within a chat.

        Searches for a message in the specified chat by its message ID. Returns the message if found.

        Args:
            chat_id (str): The ID of the chat.
            message_id (str): The ID of the message.

        Returns:
            Message: The message instance if found.

        Raises:
            MessageNotFoundException: If no message is found with the given ID.
        """

        # Validate the UUIDs
        ChatService.__validate_uuid(chat_id, "chat_id")
        ChatService.__validate_uuid(message_id, "message_id")
        messages = ChatService.get_messages_by_chat_id(chat_id)
        for message in messages:
            if message.id == message_id:
                return message
        raise MessageNotFoundException("Message not found.")

    @staticmethod
    def __validate_message_data(message_data: dict) -> None:  # pragma: no cover.
        """Private method to validate the message data.

        Ensures that all required fields in the message data are present and of the correct type.

        Args:
            message_data (dict): The message data to validate.

        Raises:
            ValueError: If the message content or IDs are missing or of the wrong type.
        """

        if message_data.get("content") is None:
            raise ValueError("The content body of the message is missing.")
        if not isinstance(message_data.get("content"), str):
            raise ValueError(
                "Wrong data type, the content body of the message is not of type string."
            )
        if len(message_data.get("content")) == 0:
            raise ValueError("The content body of the message is empty.")
        # Validate the UUIDs
        ChatService.__validate_uuid(message_data.get("sender_id"), "sender_id")
        ChatService.__validate_uuid(message_data.get("receiver_id"), "receiver_id")
        ChatService.__validate_uuid(message_data.get("chat_id"), "chat_id")

    @staticmethod
    def __validate_uuid(
        uuid_to_test: str, id_to_check: str, version=4
    ) -> None:  # pragma: no cover.
        """Validates if a given UUID is valid.

        Checks whether the provided string is a valid UUID, raising an error if invalid.

        Args:
            uuid_to_test (str): The UUID to validate.
            id_to_check (str): The identifier type for exception messages.
            version (int, optional): The UUID version to check against. Defaults to version 4.

        Raises:
            ValueError: If the UUID is invalid.
        """

        try:
            uuid.UUID(uuid_to_test, version=version)
        except ValueError as exc:
            raise ValueError(f"Invalid UUID for {id_to_check}") from exc
