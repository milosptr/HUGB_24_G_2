import uuid
from enum import Enum


class UserType(Enum):
    """
    Represents the type of user.
    """

    USER = 1
    MODERATOR = 2
    ADMIN = 3


class User:
    """
    Represents a user in the system.
    """

    def __init__(
        self,
        username,
        email,
        password,
        age,
        country,
        town,
        zip_code,
        tags,
        user_type=UserType.USER.value,
        id=None,
        min_tags_required=0 
    ):
        self.id = id if id is not None else str(uuid.uuid4())
        self.username = username
        self.email = email
        self.password = password
        self.age = age
        self.country = country
        self.town = town
        self.zip = zip_code
        self.tags = tags
        self.type = user_type
        self.min_tags_required = min_tags_required  

    def to_json(self):
        """
        Converts the user object to a JSON serializable dictionary.
        """
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "age": self.age,
            "country": self.country,
            "town": self.town,
            "zip": self.zip,
            "tags": ",".join(self.tags),  # Save tags as a comma-separated string
            "type": self.type,
            "min_tags_required": self.min_tags_required  
        }

    @classmethod
    def init_from_data(cls, data):
        """
        Initializes a user from a dictionary (e.g., loaded from a CSV).
        """
        return cls(
            id=data["id"],
            username=data["username"],
            email=data["email"],
            password=data["password"],
            age=int(data["age"]),
            country=data["country"],
            town=data["town"],
            zip_code=data["zip"],
            tags=data["tags"].split(","),
            user_type=int(data["type"]),
            min_tags_required=int(data.get("min_tags_required", 0)) 
        )
