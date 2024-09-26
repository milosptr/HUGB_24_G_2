from typing import List # For type annotation
import uuid
from .Message import Message

class Chat():
    """A chat instance between two users that contain multiple messages inside them.
        There will always be two partisipants, 
        which indicates that the chat is between those two users."""
    def __init__(self, user_id1: str, user_id2: str, id: str = None):
        self.user_id1 = user_id1
        self.user_id2 = user_id2
        self.id = id if id is not None else str(uuid.uuid4())

    @classmethod
    def init_from_data(cls, data: dict):
        """Returns a Chat object from a dictionary, which is returned from the database
            :param data: dictionary containing the Chat data
            :return: Chat object"""
        return cls(
            user_id1 = data.get('user_id1'),
            user_id2 = data.get('user_id2'),
            id = data.get('id')
        )

    def to_json(self):
        """Retusn the data in a json format"""
        return {
            'user_id1': self.user_id1,
            'user_id2': self.user_id2,
            'id': self.id,
        }

    def get_id(self) -> int:
        """Returns the id of the chat between the two users"""
        return self.id
