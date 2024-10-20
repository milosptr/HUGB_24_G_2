import uuid
import datetime
import uuid
import datetime


class Match:
    """
    Represents a 'match' interaction between two users.

    This class tracks the status of a match between two users, such as whether each user has swiped right,
    the status of the match (pending, matched, etc.), and whether the match has been blocked. It also keeps
    timestamps for when the match was created and last updated.

    Attributes:
        id (str): The unique identifier for the match, auto-generated if not provided.
        user_id (str): The ID of the user who initiated the match.
        target_id (str): The ID of the target user for the match.
        user_swiped_right (bool): Whether the initiating user has swiped right. Defaults to False.
        target_swiped_right (bool): Whether the target user has swiped right. Defaults to False.
        status (str): The current status of the match (e.g., "Pending", "Matched"). Defaults to "Pending".
        blocked (bool): Whether the match has been blocked. Defaults to False.
        created_at (datetime): The timestamp when the match was created. Auto-generated if not provided.
        updated_at (datetime): The timestamp when the match was last updated. Auto-generated if not provided.
    """

    def __init__(
        self,
        user_id: str,
        target_id: str,
        user_swiped_right: bool = False,
        target_swiped_right: bool = False,
        status: str = "Pending",
        blocked: bool = False,
        created_at: datetime.datetime = None,
        updated_at: datetime.datetime = None,
        id: str = None,
    ):
        """
        Initializes a new Match instance.

        Args:
            user_id (str): The unique ID of the user initiating the match.
            target_id (str): The unique ID of the target user.
            user_swiped_right (bool, optional): Whether the initiating user has swiped right. Defaults to False.
            target_swiped_right (bool, optional): Whether the target user has swiped right. Defaults to False.
            status (str, optional): The current status of the match (e.g., "Pending", "Matched"). Defaults to "Pending".
            blocked (bool, optional): Whether the match is blocked. Defaults to False.
            created_at (datetime, optional): The timestamp when the match was created. Defaults to the current time.
            updated_at (datetime, optional): The timestamp when the match was last updated. Defaults to the current time.
            id (str, optional): The unique ID of the match. A new UUID is generated if not provided.
        """
        self.id = id if id else str(uuid.uuid4())
        self.user_id = user_id
        self.target_id = target_id
        self.user_swiped_right = user_swiped_right
        self.target_swiped_right = target_swiped_right
        self.status = status
        self.blocked = blocked
        self.created_at = created_at if created_at else datetime.datetime.now()
        self.updated_at = updated_at if updated_at else datetime.datetime.now()

    def to_dict(self) -> dict:
        """
        Converts the Match object into a dictionary format.

        This method formats the Match object into a dictionary suitable for JSON serialization,
        including converting datetime objects to ISO format.

        Returns:
            dict: A dictionary representation of the Match object, including 'id', 'user_id',
                  'target_id', 'user_swiped_right', 'target_swiped_right', 'status', 'blocked',
                  'created_at', and 'updated_at'.
        """
        return {
            "id": self.id,
            "user_id": self.user_id,
            "target_id": self.target_id,
            "user_swiped_right": self.user_swiped_right,
            "target_swiped_right": self.target_swiped_right,
            "status": self.status,
            "blocked": self.blocked,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def init_from_data(cls, data: dict) -> "Match":
        """
        Initializes a Match object from a dictionary of data.

        This method is used to create a Match instance from data typically loaded from a database or CSV file.

        Args:
            data (dict): A dictionary containing the match data, with keys for 'id', 'user_id', 'target_id',
                         'user_swiped_right', 'target_swiped_right', 'status', 'blocked', 'created_at',
                         and 'updated_at'.

        Returns:
            Match: A new Match object populated with the provided data.
        """
        return cls(
            id=data.get("id"),
            user_id=data["user_id"],
            target_id=data["target_id"],
            user_swiped_right=data.get("user_swiped_right", False),
            target_swiped_right=data.get("target_swiped_right", False),
            status=data.get("status", "Pending"),
            blocked=data.get("blocked", False),
            created_at=datetime.datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.datetime.fromisoformat(data["updated_at"]),
        )
