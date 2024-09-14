import uuid
from datetime import datetime


class Like:
    def __init__(self, id: str or None, user_id: int, post_id: int or None, comment_id: int or None, created_at: datetime or None):
        self.id = id if id is not None else str(uuid.uuid4())
        self.user_id = user_id
        self.post_id = post_id
        self.comment_id = comment_id
        self.created_at = created_at if created_at is not None else datetime.now()
