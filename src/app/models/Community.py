import uuid
import datetime
import json


class Community:
    """
    Represents a community in the system.

    A community contains various attributes such as a unique identifier, name, description,
    associated tags, admin users, members, and posts. It also tracks when the community was created.

    Attributes:
        id (str): The unique identifier for the community.
        name (str): The name of the community.
        description (str): A description of the community's purpose or theme.
        tags (list): A list of tags associated with the community.
        admins (list): A list of admin user IDs responsible for managing the community.
        members (list): A list of member user IDs participating in the community.
        posts (list): A list of post IDs related to the community.
        created_at (str): The timestamp when the community was created, in ISO format.
    """

    def __init__(
        self,
        id: str or None,
        name: str,
        description: str = None,
        tags: list = None,
        admins: list = None,
        members: list = None,
        posts: list = None,
    ):
        """
        Initializes a new Community instance.

        Args:
            id (str, optional): The unique ID of the community. A new UUID is generated if not provided.
            name (str): The name of the community (cannot be empty).
            description (str, optional): A description of the community (default is an empty string).
            tags (list, optional): A list of tags associated with the community (default is an empty list).
            admins (list, optional): A list of admin user IDs managing the community (default is an empty list).
            members (list or str, optional): A list of member user IDs participating in the community.
                                             If passed as a string, it will be converted to a list (default is an empty list).
            posts (list, optional): A list of post IDs related to the community (default is an empty list).

        Raises:
            ValueError: If the `name` parameter is not provided.
        """
        if not name:
            raise ValueError("Community name is required")

        self.id = id if id is not None else str(uuid.uuid4())
        self.name = name
        self.description = description if description is not None else ""
        self.tags = tags if tags is not None else []
        self.posts = posts if posts is not None else []

        # Ensure members is a list, even if it's passed as a string (e.g., from a JSON field).
        if isinstance(members, str):
            try:
                self.members = json.loads(members)
            except json.JSONDecodeError:
                self.members = []
        else:
            self.members = members if members is not None else []

        self.admins = admins if admins is not None else []
        self.created_at = datetime.datetime.now().isoformat()

    @classmethod
    def init_from_data(cls, data: dict) -> "Community":
        """
        Initializes a Community instance from a dictionary of data.

        This method is typically used to load a Community object from data stored in a database.

        Args:
            data (dict): A dictionary containing community data, including 'id', 'name', 'description',
                         'tags', 'admins', 'members', and 'posts'.

        Returns:
            Community: A new Community object initialized with the provided data.
        """
        members = data.get("members", [])
        if isinstance(members, str):
            try:
                members = json.loads(members)  # Convert from JSON string to list
            except json.JSONDecodeError:
                members = []  # Fallback to an empty list if JSON parsing fails

        return cls(
            id=data.get("id"),
            name=data.get("name"),
            description=data.get("description"),
            tags=data.get("tags") if data.get("tags") else [],
            posts=data.get("posts") if data.get("posts") else [],
            members=members,
            admins=data.get("admins") if data.get("admins") else [],
        )

    def to_dict(self) -> dict:
        """
        Converts the Community object into a dictionary format.

        This method returns the community's attributes in a dictionary format, which is useful for
        JSON serialization or for passing data in structured formats.

        Returns:
            dict: A dictionary representation of the Community object, including 'id', 'name',
                  'description', 'tags', 'admins', 'members', 'posts', and 'created_at'.
        """
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "tags": self.tags,
            "posts": self.posts,
            "members": self.members,
            "admins": self.admins,
            "created_at": self.created_at,
        }

    def to_json(self) -> dict:
        """
        Converts the Community object into a JSON-serializable dictionary.

        This method returns a dictionary suitable for conversion to a JSON object. It is similar
        to the `to_dict` method but specifically tailored for JSON serialization.

        Returns:
            dict: A JSON-serializable dictionary representation of the Community object.
        """
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "tags": self.tags,
            "posts": self.posts,
            "members": self.members,
            "admins": self.admins,
            "created_at": self.created_at,
        }

    def add_member(self, user_id: str):
        """
        Adds a new member to the community.

        Args:
            user_id (str): The ID of the user to add to the community.
        """
        self.members.append(user_id)
