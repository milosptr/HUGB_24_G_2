from typing import List  # For type annotation
import uuid


class Chat:
    """
    Represents a chat instance between two users.

    Each chat contains multiple messages exchanged between two users.
    There are always exactly two participants in a chat, identified by their user IDs.
    The chat is uniquely identified by an ID, which is generated if not provided.

    Attributes:
        user_id1 (str): The unique ID of the first user participating in the chat.
        user_id2 (str): The unique ID of the second user participating in the chat.
        id (str): The unique identifier for the chat, auto-generated if not provided.
    """

    def __init__(self, user_id1: str, user_id2: str, id: str = None):
        """
        Initializes a new Chat instance.

        Args:
            user_id1 (str): The unique ID of the first user in the chat.
            user_id2 (str): The unique ID of the second user in the chat.
            id (str, optional): The unique ID of the chat. If not provided, a new UUID will be generated.
        """
        self.user_id1 = user_id1
        self.user_id2 = user_id2
        self.id = id if id is not None else str(uuid.uuid4())

    @classmethod
    def init_from_data(cls, data: dict):
        """
        Initializes a Chat instance from a dictionary of data.

        This method is typically used to instantiate a Chat object from data loaded
        from a database or CSV file.

        Args:
            data (dict): A dictionary containing the chat data, with keys for 'user_id1', 'user_id2', and 'id'.

        Returns:
            Chat: A new Chat instance populated with the provided data.
        """
        return cls(
            user_id1=data.get("user_id1"),
            user_id2=data.get("user_id2"),
            id=data.get("id"),
        )

    def to_json(self) -> dict:
        """
        Converts the Chat instance into a JSON-serializable dictionary.

        This method formats the Chat object into a dictionary that can be serialized
        into JSON format for API responses or storage.

        Returns:
            dict: A dictionary representation of the Chat instance, with 'user_id1', 'user_id2', and 'id'.
        """
        return {
            "user_id1": self.user_id1,
            "user_id2": self.user_id2,
            "id": self.id,
        }
