import uuid
import datetime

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

    def __init__(self, name, description, tags, admins=None, members=None, posts=None):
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
        self.uid = str(uuid.uuid4())
        self.name = name
        self.description = description
        self.tags = tags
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
            'uid': self.uid,
            'name': self.name,
            'description': self.description,
            'tags': self.tags,
            'posts': self.posts,
            'members': self.members,
            'admins': self.admins,
            'created_at': self.created_at
        }
