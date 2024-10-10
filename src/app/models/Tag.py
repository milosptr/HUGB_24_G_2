import uuid
from datetime import datetime

class Tag:
    """ Model class for a tag object. Tags to match interests between users and communities.""" 
    def __init__(self, name, 
                 description=None, 
                 tag_id=None, 
                 created_at=None, 
                 updated_at=None):
        """
        Initialize a Tag object. Generate UUID and timestamps if not provided.
        """
        self.id = tag_id if tag_id else str(uuid.uuid4())  # Generate new UUID if not provided
        self.name = name
        self.description = description if description else ""
        self.created_at = created_at if created_at else datetime.now()
        self.updated_at = updated_at if updated_at else self.created_at

    @classmethod
    def _init_from_data(cls, data):
        """
        Initialize a Tag object from a dictionary returned from the database.
        """
        return cls(
            tag_id=data.get('id'),
            name=data.get('name'),
            description=data.get('description'),
            created_at=data.get('created_at'),
            updated_at=data.get('updated_at')
        )   
    @classmethod
    def to_json(cls, tag):
        """
        Convert a Tag object to a dictionary for JSON serialization.
        """
        return {
            'id': tag.id,
            'name': tag.name,
            'description': tag.description,
            'created_at': tag.created_at,
            'updated_at': tag.updated_at
        }
