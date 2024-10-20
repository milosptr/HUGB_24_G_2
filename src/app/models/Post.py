import datetime
import uuid


class Post:
    """
    Represents a post within a community.

    Each post is uniquely identified by an ID and contains information about the community
    it belongs to, the title, content, and the author who created it. The post also tracks
    timestamps for when it was created and last updated.

    Attributes:
        id (str): The unique identifier for the post, auto-generated if not provided.
        community_id (int): The unique ID of the community the post belongs to.
        title (str): The title of the post.
        content (str): The content or body of the post.
        author_id (int): The unique ID of the user who authored the post.
        created_at (datetime): The timestamp when the post was created, auto-generated if not provided.
        updated_at (datetime): The timestamp when the post was last updated, auto-generated if not provided.
    """

    def __init__(
        self,
        id: str or None,
        community_id: int,
        title: str,
        content: str,
        author: int,
        created_at: datetime = None,
        updated_at: datetime = None,
    ):
        """
        Initializes a new Post instance.

        Args:
            id (str, optional): The unique ID of the post. A new UUID is generated if not provided.
            community_id (int): The unique ID of the community the post belongs to.
            title (str): The title of the post.
            content (str): The content or body of the post.
            author (int): The unique ID of the user who authored the post.
            created_at (datetime, optional): The timestamp when the post was created. Defaults to the current time.
            updated_at (datetime, optional): The timestamp when the post was last updated. Defaults to the current time.
        """
        self.id = id if id is not None else str(uuid.uuid4())
        self.community_id = community_id
        self.title = title
        self.content = content
        self.author_id = author
        self.created_at = (
            created_at if created_at is not None else datetime.datetime.now()
        )
        self.updated_at = (
            updated_at if updated_at is not None else datetime.datetime.now()
        )

    @classmethod
    def init_from_data(cls, data: dict) -> "Post":
        """
        Initializes a Post object from a dictionary of data.

        This method is used to create a Post instance from data typically loaded from a database.

        Args:
            data (dict): A dictionary containing the post data, with keys for 'id', 'community_id', 'title',
                         'content', 'author_id', 'created_at', and 'updated_at'.

        Returns:
            Post: A new Post object populated with the provided data.
        """
        return cls(
            id=data.get("id", None),
            community_id=data.get("community_id"),
            title=data.get("title"),
            content=data.get("content"),
            author=data.get("author_id"),
            created_at=data.get("created_at", None),
            updated_at=data.get("updated_at", None),
        )

    def to_json(self) -> dict:
        """
        Converts the Post object into a JSON-serializable dictionary.

        This method returns the post's attributes in a dictionary format, which can be used for
        JSON serialization or API responses.

        Returns:
            dict: A dictionary representation of the Post object, including 'id', 'community_id',
                  'title', 'content', 'author_id', 'created_at', and 'updated_at'.
        """
        return {
            "id": self.id,
            "community_id": self.community_id,
            "title": self.title,
            "content": self.content,
            "author_id": self.author_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    def get_comments(self) -> list:
        """
        Retrieves all comments associated with the post.

        This method interacts with the CommentService to fetch all comments associated with
        the post by its unique ID.

        Returns:
            list: A list of Comment objects associated with the post.
        """
        from src.app.business.CommentService import CommentService

        return CommentService.get_comments_by_post_id(self.id)

    def get_likes(self) -> list:
        """
        Retrieves all likes associated with the post.

        This method interacts with the LikeService to fetch all likes associated with
        the post by its unique ID.

        Returns:
            list: A list of Like objects associated with the post.
        """
        from src.app.business.LikeService import LikeService

        return LikeService.get_post_likes(self.id)
