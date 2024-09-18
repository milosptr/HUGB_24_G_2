import datetime
import uuid


class Post:
    def __init__(self, id: str or None, community_id: int, title: str, content: str, author: int,
                 created_at: datetime = None, updated_at: datetime = None):
        self.id = id if id is not None else str(uuid.uuid4())
        self.community_id = community_id
        self.title = title
        self.content = content
        self.author_id = author
        self.created_at = created_at if created_at is not None else datetime.datetime.now()
        self.updated_at = updated_at if updated_at is not None else datetime.datetime.now()

    @classmethod
    def init_from_data(cls, data: dict) -> 'Post':
        """
        Initialize a Post object from a dictionary returned from the database
        :param data: dict containing the post data
        :return: Post object
        """
        return cls(
            id=data.get('id', None),
            community_id=data.get('community_id'),
            title=data.get('title'),
            content=data.get('content'),
            author=data.get('author_id'),
            created_at=data.get('created_at', None),
            updated_at=data.get('updated_at', None)
        )

    def to_json(self) -> dict:
        """
        Convert the Post object to a dictionary for JSON serialization
        :return: JSON representation of the Post object
        """
        return {
            'id': self.id,
            'community_id': self.community_id,
            'title': self.title,
            'content': self.content,
            'author_id': self.author_id,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def get_comments(self) -> list:
        """
        Get all comments for the post
        :return: list of Comment objects
        """
        from src.app.business.CommentService import CommentService
        return CommentService.get_comments_by_post_id(self.id)

    def get_likes(self) -> list:
        """
        Get all likes for the post
        :return: list of Like objects
        """
        from src.app.business.LikeService import LikeService
        return LikeService.get_post_likes(self.id)
