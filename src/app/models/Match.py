import uuid
import datetime


class Match:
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
        Initialize the Match object.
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

    def to_dict(self):
        """
        Convert the Match object to a dictionary.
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
    def init_from_data(cls, data: dict):
        """
        Initialize Match object from dictionary data.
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
