import uuid
from datetime import datetime


class Like:
    def __init__(self, id: str or None, user_id: str, post_id: str or None, comment_id: str or None, created_at: datetime or None):
        self.id = id if id is not None else str(uuid.uuid4())
        self.user_id = user_id
        self.post_id = post_id
        self.comment_id = comment_id
        self.created_at = created_at if created_at is not None else datetime.now()

    @classmethod
    def init_from_data(cls, data: dict) -> 'Like':
        """
        Initialize a Like object from a dictionary returned from the database
        :param data: dict containing the like data
        :return: Like object
        """
        return cls(
            id=data.get('id', None),
            user_id=data.get('user_id'),
            post_id=data.get('post_id', None),
            comment_id=data.get('comment_id', None),
            created_at=data.get('created_at', None)
        )

    def to_json(self) -> dict:
        """
        Convert the Like object to a dictionary for JSON serialization
        :return: Like object
        """
        return {
            'id': self.id,
            'user_id': self.user_id,
            'post_id': self.post_id,
            'comment_id': self.comment_id,
            'created_at': self.created_at
        }
