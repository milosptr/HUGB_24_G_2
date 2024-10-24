from enum import Enum
from math import radians, sin, cos, sqrt, atan2
import uuid


class UserType(Enum):
    """
    Represents the type of a user in the system.

    UserType is an enumeration that defines three possible user roles:
    - USER (1): A regular user with basic privileges.
    - MODERATOR (2): A user with moderation privileges.
    - ADMIN (3): A user with administrative privileges.
    """

    USER = 1
    MODERATOR = 2
    ADMIN = 3


class User:
    """
    Represents a user in the system.

    This class defines the structure of a user, including their username, email, password,
    age, location details (country, town, ZIP), user tags, and their user type (e.g., USER, MODERATOR, ADMIN).
    The user can also specify the minimum number of tags required for matching purposes.

    Attributes:
        id (str): The unique identifier for the user, auto-generated if not provided.
        username (str): The username of the user.
        email (str): The email address of the user.
        password (str): The hashed password of the user.
        age (int): The age of the user.
        country (str): The country where the user resides.
        town (str): The town where the user resides.
        zip (str): The ZIP code of the user's location.
        tags (list): A list of tags (interests or preferences) associated with the user.
        type (int): The type of user (e.g., USER, MODERATOR, ADMIN), default is USER.
        min_tags_required (int): The minimum number of matching tags required for user matching purposes.
    """

    def __init__(
        self,
        username: str,
        email: str,
        password: str,
        age: int,
        country: str,
        town: str,
        zip_code: str,
        tags: list,
        user_type: int = UserType.USER.value,
        id: int = None,
        min_tags_required: int = 0,
        latitude: int = 0,
        longitude: int = 0,
    ):
        """
        Initializes a new User instance.

        Args:
            username (str): The username of the user.
            email (str): The email address of the user.
            password (str): The hashed password of the user.
            age (int): The age of the user.
            country (str): The country where the user resides.
            town (str): The town where the user resides.
            zip_code (str): The ZIP code of the user's location.
            tags (list): A list of tags (interests or preferences) associated with the user.
            user_type (int, optional): The type of user (default is USER).
            id (str, optional): The unique ID of the user. A new UUID is generated if not provided.
            min_tags_required (int, optional): The minimum number of matching tags required for matching purposes (default is 0).
        """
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
        self.latitude = latitude
        self.longitude = longitude

    def to_json(self) -> dict:
        """
        Converts the User object into a JSON-serializable dictionary.

        This method formats the User object into a dictionary suitable for JSON serialization,
        including converting the tags list to a comma-separated string.

        Returns:
            dict: A dictionary representation of the User object, including 'id', 'username',
                  'email', 'age', 'country', 'town', 'zip', 'tags', 'type', and 'min_tags_required'.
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
            "min_tags_required": self.min_tags_required,
            "latitude": self.latitude,
            "longitude": self.longitude
        }

    @classmethod
    def init_from_data(cls, data: dict) -> "User":
        """
        Initializes a User object from a dictionary of data.

        This method creates a User instance from data typically loaded from a database or CSV file.

        Args:
            data (dict): A dictionary containing the user data, with keys for 'id', 'username',
                         'email', 'password', 'age', 'country', 'town', 'zip', 'tags', 'type',
                         and 'min_tags_required'.

        Returns:
            User: A new User object populated with the provided data.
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
            tags=data["tags"].split(
                ","
            ),  # Split the comma-separated string back into a list
            user_type=int(data["type"]),
            min_tags_required=int(data.get("min_tags_required", 0)),
            latitude=float(data.get("latitude", 0)),
            longitude=float(data.get("longitude", 0))
        )

    def is_within_radius(self, other_user):
        """
        Check if another point is within the user's radius.
        """
        other_lat = other_user.latitude
        other_lon = other_user.longitude
        # Radius of the Earth in kilometers
        r = 6371.0

        lat1, lon1 = radians(self.latitude), radians(self.longitude)
        lat2, lon2 = radians(other_lat), radians(other_lon)

        dlon = lon2 - lon1
        dlat = lat2 - lat1

        a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        distance = r * c

        return distance <= 50
