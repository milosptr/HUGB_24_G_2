# Relative path: ..\app\models\Community.py
import uuid
import datetime
import json

class Community:
    """
    A class to represent a community.

    Attributes:
    -----------
    id : str
        Unique identifier for the community.
    name : str
        Name of the community.
    description : str
        Description of the community.
    tags : list
        Tags associated with the community.
    admins : list
        List of admin users in the community.
    members : list
        List of members in the community.
    posts : list
        List of posts in the community.
    """

    def __init__(self,
                 id: str or None,
                 name,
                 description=None,
                 tags=None,
                 admins=None,
                 members=None,
                 posts=None):
        """
        Constructs all the necessary attributes for the community object and assigns a unique identifier.

        Parameters:
        -----------
        name : str
            Name of the community.
        description : str
            Description of the community.
        tags : list
            Tags associated with the community.
        admins : list, optional
            List of admin users in the community (default is None).
        members : list, optional
            List of members in the community (default is None).
        posts : list, optional
            List of posts in the community (default is None).
        """
        if not name: # This conditional statement is required to check if the name is not empty
            raise ValueError("Community name is required")
        self.id = id if id is not None else str(uuid.uuid4())
        self.name = name
        self.description = description if description is not None else ''
        self.tags = tags if tags is not None else []
        self.posts = posts if posts is not None else []
        # Ensure members is a list, even if it's passed as a string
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
    def init_from_data(cls, data: dict) -> 'Community':
        """Initialise data from our 'database' as a class instance"""
        # Ensure members is a list, even if it's stored as a string
        # This is because we load in strings from the json object, which makes updating tricky
        # This way we can use json.loads() to load in a string as a list
        members = data.get('members', [])
        if isinstance(members, str):
            try:
                members = json.loads(members)  # Convert from JSON string to list
            except json.JSONDecodeError: # If we get the wrong format
                members = []  # Fallback to an empty list if JSON parsing fails

        return cls(
            id=data.get('id'),
            name=data.get('name'),
            description=data.get('description'),
            tags=data.get('tags') if data.get('tags') else [],
            posts=data.get('posts') if data.get('posts') else [],
            members=members,
            admins=data.get('admins') if data.get('admins') else []
        )

    def to_dict(self):
        """
        Converts the community object to a dictionary.

        Returns:
        --------
        dict
            A dictionary representation of the community object.
        """
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'tags': self.tags,
            'posts': self.posts,
            'members': self.members,
            'admins': self.admins,
            'created_at': self.created_at
        }

    def to_json(self) -> dict:
        """
        Converts the community object to a JSON string.

        Returns:
        --------
        str
            A JSON string representation of the community object.
        """

        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'tags': self.tags,
            'posts': self.posts,
            'members': self.members,
            'admins': self.admins,
            'created_at': self.created_at
        }

    def add_member(self, user_id: str):
        """Add a member to the community"""
        self.members.append(user_id)
