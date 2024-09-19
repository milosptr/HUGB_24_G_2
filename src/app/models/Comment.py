import uuid
from datetime import datetime


class Comment:
    def __init__(self, id: str or None, content: str, user_id: int, post_id: int or None, reply_to: int or None, created_at: datetime or None):
        self.id = id if id is not None else str(uuid.uuid4())
        self.content = content
        self.user_id = user_id
        self.post_id = post_id
        self.reply_to = reply_to
        self.created_at = created_at if created_at is not None else datetime.now()
        
    @classmethod
    def init_from_data(cls, data: dict):
        """
        Initialize a Comment object from a dictionary returned from the database
        :param data: dict containing the comment data
        :return: Comment object
        """
        return cls(
            id=data.get('id'),
            content=data.get('content'),
            user_id=data.get('user_id'),
            post_id=data.get('post_id'),
            reply_to=data.get('reply_to', None),
            created_at=data.get('created_at', None)
        )

    def to_json(self):
        replies = self.replies if hasattr(self, 'replies') else []

        return {
            'id': self.id,
            'content': self.content,
            'user_id': self.user_id,
            'post_id': self.post_id,
            'reply_to': self.reply_to,
            'replies': [reply.to_json() for reply in replies],
            'created_at': self.created_at
        }

    def get_likes(self) -> list:
        """
        Get all likes for the comment
        :return: list of Like objects
        """
        from src.app.business.LikeService import LikeService
        return LikeService.get_comment_likes(self.id)
