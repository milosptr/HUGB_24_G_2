import uuid
from datetime import datetime


class Like:
    """
    Represents a 'Like' interaction made by a user on a post or comment.

    Each Like is uniquely identified by an ID and contains references to the user who made the like,
    and optionally, either a post or comment that the like is associated with. The like also tracks
    when it was created.

    Attributes:
        id (str): The unique identifier for the like, auto-generated if not provided.
        user_id (str): The unique ID of the user who created the like.
        post_id (str, optional): The ID of the post associated with the like, if applicable.
        comment_id (str, optional): The ID of the comment associated with the like, if applicable.
        created_at (datetime): The timestamp when the like was created, auto-generated if not provided.
    """

    def __init__(
        self,
        id: str or None,
        user_id: str,
        post_id: str or None,
        comment_id: str or None,
        created_at: datetime or None,
    ):
        """
        Initializes a new Like instance.

        Args:
            id (str, optional): The unique ID of the like. A new UUID is generated if not provided.
            user_id (str): The unique ID of the user who liked the post or comment.
            post_id (str, optional): The ID of the post that was liked, if applicable.
            comment_id (str, optional): The ID of the comment that was liked, if applicable.
            created_at (datetime, optional): The timestamp when the like was created. If not provided,
                                             the current time will be used.
        """
        self.id = id if id is not None else str(uuid.uuid4())
        self.user_id = user_id
        self.post_id = post_id
        self.comment_id = comment_id
        self.created_at = created_at if created_at is not None else datetime.now()

    @classmethod
    def init_from_data(cls, data: dict) -> "Like":
        """
        Initializes a Like object from a dictionary of data.

        This method is used to create a Like instance from data typically loaded from a database.

        Args:
            data (dict): A dictionary containing the like data. Expected keys include 'id', 'user_id',
                         'post_id', 'comment_id', and 'created_at'.

        Returns:
            Like: A new Like object populated with the provided data.
        """
        return cls(
            id=data.get("id", None),
            user_id=data.get("user_id"),
            post_id=data.get("post_id", None),
            comment_id=data.get("comment_id", None),
            created_at=data.get("created_at", None),
        )

    def to_json(self) -> dict:
        """
        Converts the Like instance into a JSON-serializable dictionary.

        This method formats the Like object into a dictionary that can be serialized
        into JSON format for API responses or storage.

        Returns:
            dict: A dictionary representation of the Like instance, including 'id', 'user_id',
                  'post_id', 'comment_id', and 'created_at'.
        """
        return {
            "id": self.id,
            "user_id": self.user_id,
            "post_id": self.post_id,
            "comment_id": self.comment_id,
            "created_at": self.created_at,
        }
