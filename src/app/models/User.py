import uuid


class User:
    """
    Represents a user in the system.
    """

    def __init__(self, username, email, password, age, country, town, tags, id=None):
        self.id = id if id is not None else str(uuid.uuid4())
        self.username = username
        self.email = email
        self.password = password
        self.age = age
        self.country = country
        self.town = town
        self.tags = tags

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
            "tags": ",".join(self.tags),  # Save tags as a comma-separated string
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
            tags=data["tags"].split(","),
        )
