import uuid
from datetime import datetime


class Message:
    """
    Represents a message exchanged between two users in a chat.

    Each message is associated with a specific chat via the chat ID, allowing it to be connected
    to the relevant conversation. Messages store information about the sender, receiver,
    content, and timestamps for when the message was sent, seen, created, and updated.

    Attributes:
        id (str): The unique identifier for the message, auto-generated if not provided.
        content (str): The text content of the message.
        sender_id (str): The unique ID of the user sending the message.
        receiver_id (str): The unique ID of the user receiving the message.
        chat_id (str): The ID of the chat to which the message belongs.
        sent_at (datetime): The timestamp when the message was sent, auto-generated upon message creation.
        seen_at (datetime, optional): The timestamp when the message was seen by the receiver, initially None.
        created_at (datetime): The timestamp when the message was created, auto-generated.
        updated_at (datetime, optional): The timestamp when the message was last updated, initially None.
    """

    def __init__(
        self,
        content: str,
        sender_id: str,
        receiver_id: str,
        chat_id: str,
        id: str = None,
    ):
        """
        Initializes a new Message instance.

        Args:
            content (str): The text content of the message.
            sender_id (str): The unique ID of the user sending the message.
            receiver_id (str): The unique ID of the user receiving the message.
            chat_id (str): The ID of the chat to which the message belongs.
            id (str, optional): The unique ID of the message. If not provided, a new UUID is generated.
        """
        self.id = id if id is not None else str(uuid.uuid4())
        self.content = content
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.chat_id = chat_id
        self.sent_at = datetime.now()
        self.seen_at = None
        self.created_at = datetime.now()
        self.updated_at = None

    def get(self) -> str:  # pragma: no cover.
        """
        Retrieves the content of the message.

        Returns:
            str: The content of the message.
        """
        return self.content

    def to_json(self) -> dict:
        """
        Converts the Message object into a JSON-serializable dictionary.

        This method returns the message's attributes in a dictionary format, which can be used
        for JSON serialization or API responses.

        Returns:
            dict: A dictionary representation of the Message object, including 'id', 'content',
                  'sender_id', 'receiver_id', 'chat_id', 'sent_at', 'seen_at', 'created_at',
                  and 'updated_at'.
        """
        return {
            "id": self.id,
            "content": self.content,
            "sender_id": self.sender_id,
            "receiver_id": self.receiver_id,
            "chat_id": self.chat_id,
            "sent_at": self.sent_at,
            "seen_at": self.seen_at,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    @classmethod
    def init_from_data(cls, data: dict) -> "Message":
        """
        Initializes a Message object from a dictionary of data.

        This method creates a Message instance from data typically loaded from a database.

        Args:
            data (dict): A dictionary containing the message data. Expected keys include 'content',
                         'sender_id', 'receiver_id', 'chat_id', and 'id'.

        Returns:
            Message: A new Message object populated with the provided data.
        """
        return cls(
            content=data.get("content"),
            sender_id=data.get("sender_id"),
            receiver_id=data.get("receiver_id"),
            chat_id=data.get("chat_id"),
            id=data.get("id"),
        )

    def seen(self) -> None:  # pragma: no cover.
        """
        Marks the message as seen by the receiver.

        This method updates the 'seen_at' timestamp to the current time when the receiver views the message.
        """
        self.seen_at = datetime.now()

    def update(self, content: str) -> str:  # pragma: no cover.
        """
        Updates the content of the message and sets the 'updated_at' timestamp.

        Args:
            content (str): The new content for the message.

        Returns:
            str: The updated content of the message.
        """
        self.content = content
        self.updated_at = datetime.now()
        return self.content
