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
        self.members = members if members is not None else []
        self.admins = admins if admins is not None else []
        self.created_at = datetime.datetime.now().isoformat()

    @classmethod
    def init_from_data(cls, data: dict) -> 'Community':
        """ initialize a Community object from a dictionary returned from the database """
        return cls(
            id=data.get('id'),
            name=data.get('name'),
            description=data.get('description'),
            tags=data.get('tags') if data.get('tags') else [],
            posts=data.get('posts') if data.get('posts') else [],
            members=data.get('members') if data.get('members') else [],
            admins=data.get('admins') if data.get('admins') else []   
        )
    def get_members(self) -> list:
        """
        Get all members of the community.

        Returns:
        --------
        list
            A list of member objects.
        """
        from src.app.business.UserService import UserService
        return UserService.get_users_by_ids(self.members)
    
    def get_tags(self) -> list:
        """
        Get all tags associated with the community.

        Returns:
        --------
        list
            A list of tag objects.
        """
        from src.app.business.TagService import TagService
        return TagService.get_tags_by_ids(self.tags)
    
    def get_posts(self) -> list:
        """
        Get all posts in the community.

        Returns:
        --------
        list
            A list of post objects.
        """
        from src.app.business.PostService import PostService
        return PostService.get_posts_by_ids(self.posts)
    
    def add_member(self, user_id: str):
        """
        Add a member to the community.

        Parameters:
        -----------
        user_id : str
            The user ID of the member to be added.
        """
        if user_id not in self.members:
            self.members.append(user_id)

    def remove_member(self, user_id: str):
        """
        Remove a member from the community.

        Parameters:
        -----------
        user_id : str
            The user ID of the member to be removed.
        """
        if user_id in self.members:
            self.members.remove(user_id)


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
