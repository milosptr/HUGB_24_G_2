import uuid
import datetime
import json

class Community:
    """
    A class to represent a community.

    Attributes:
    -----------
    uid : str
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

    def __init__(self,id: str or None, name, description=None, tags=None, admins=None, members=None, posts=None):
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
        self.id = id if id is not None else str(uuid.uuid4())
        self.name = name
        self.description = description if description is not None else ''
        self.tags = tags if tags is not None else []
        self.posts = posts if posts is not None else []
        self.members = members if members is not None else []
        self.admins = admins if admins is not None else []
        self.created_at = datetime.datetime.now().isoformat()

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
    
    def to_json(self):
        """
        Converts the community object to a JSON string.

        Returns:
        --------
        str
            A JSON string representation of the community object.
        """
        return json.dumps(self.to_dict())
