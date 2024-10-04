from datetime import datetime
import uuid

class Message():
    """Creates a message object which which connects to a chat between two users,
        The message connects to the chat via the chat id to know which chat it blongs to"""
    def __init__(self, content: str, sender_id: str, receiver_id: str, chat_id: str, id: str = None):
        self.id = id if id is not None else str(uuid.uuid4())
        self.content = content
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.chat_id = chat_id
        self.sent_at = datetime.now() # Auto initialized by the time the message body is created?
        self.seen_at = None
        self.created_at = datetime.now() # When the message is created
        self.updated_at = None

    def get(self) -> str: # pragma: no cover.
        """Get the content of the message"""
        return self.content

    def to_json(self) -> dict:
        """Get's the data from the Message Instance as a dictionary or json object"""
        return {
            'id': self.id,
            'content': self.content,
            'sender_id': self.sender_id,
            'receiver_id': self.receiver_id,
            'chat_id': self.chat_id,
            'sent_at': self.sent_at,
            'seen_at': self.seen_at,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    @classmethod
    def init_from_data(cls, data: dict):
        """Returns a Message object from a dictionary, which is returned from the database
            :param data: dictionary containing the Chat data
            :return: Chat object"""
        return cls(
            content = data.get('content'),
            sender_id = data.get('sender_id'),
            receiver_id = data.get('receiver_id'),
            chat_id = data.get('chat_id'),
            id = data.get('id'),
        )

    def seen(self) -> None: # pragma: no cover.
        """Updates the message when it's 'seen' by the reciever"""
        self.seen_at = datetime.now()

    def update(self, content: str) -> str: # pragma: no cover.
        """Edit a messages content, set the update datetime and 
            return the newly edited message"""
        self.content = content
        self.updated_at = datetime.now()
        return self.content

