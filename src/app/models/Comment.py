import uuid
from datetime import datetime


class Comment:
    """
    Represents a comment made by a user on a post or as a reply to another comment.

    Each comment is uniquely identified by an ID and contains content, user information,
    and optional references to the post or comment it is replying to. The comment also
    tracks its creation time and can store replies if present.

    Attributes:
        id (str): The unique identifier for the comment, auto-generated if not provided.
        content (str): The text content of the comment.
        user_id (int): The unique ID of the user who created the comment.
        post_id (int, optional): The ID of the post the comment is associated with, if applicable.
        reply_to (int, optional): The ID of the comment this comment is replying to, if applicable.
        created_at (datetime): The timestamp when the comment was created, auto-generated if not provided.
    """

    def __init__(
        self,
        id: str or None,
        content: str,
        user_id: int,
        post_id: int or None,
        reply_to: int or None,
        created_at: datetime or None,
    ):
        """
        Initializes a new Comment instance.

        Args:
            id (str, optional): The unique ID of the comment. A new UUID is generated if not provided.
            content (str): The text content of the comment.
            user_id (int): The unique ID of the user who created the comment.
            post_id (int, optional): The ID of the post the comment is associated with, if applicable.
            reply_to (int, optional): The ID of the comment this comment is replying to, if applicable.
            created_at (datetime, optional): The timestamp when the comment was created. If not provided,
                                             the current time will be used.
        """
        self.id = id if id is not None else str(uuid.uuid4())
        self.content = content
        self.user_id = user_id
        self.post_id = post_id
        self.reply_to = reply_to
        self.created_at = created_at if created_at is not None else datetime.now()

    @classmethod
    def init_from_data(cls, data: dict):
        """
        Initializes a Comment object from a dictionary of data.

        This method is used to create a Comment instance from data typically loaded from a database.

        Args:
            data (dict): A dictionary containing the comment data. Expected keys include 'id', 'content',
                         'user_id', 'post_id', 'reply_to', and 'created_at'.

        Returns:
            Comment: A new Comment object populated with the provided data.
        """
        return cls(
            id=data.get("id"),
            content=data.get("content"),
            user_id=data.get("user_id"),
            post_id=data.get("post_id"),
            reply_to=data.get("reply_to", None),
            created_at=data.get("created_at", None),
        )

    def to_json(self) -> dict:
        """
        Converts the Comment instance into a JSON-serializable dictionary.

        This method formats the Comment object and any nested replies into a dictionary
        that can be serialized into JSON format for API responses or storage.

        Returns:
            dict: A dictionary representation of the Comment instance, including 'id', 'content',
                  'user_id', 'post_id', 'reply_to', 'replies', and 'created_at'.
        """
        replies = self.replies if hasattr(self, "replies") else []

        return {
            "id": self.id,
            "content": self.content,
            "user_id": self.user_id,
            "post_id": self.post_id,
            "reply_to": self.reply_to,
            "replies": [reply.to_json() for reply in replies],
            "created_at": self.created_at,
        }

    def get_likes(self) -> list:
        """
        Retrieves all likes for the comment.

        This method interacts with the LikeService to fetch all the likes associated with
        the comment based on its unique ID.

        Returns:
            list: A list of Like objects associated with the comment.
        """
        from src.app.business.LikeService import LikeService

        return LikeService.get_comment_likes(self.id)
