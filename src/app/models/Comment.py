import uuid
from datetime import datetime


class Comment:
    def __init__(self, id: str or None, content: str, user_id: int, post_id: int or None, replied_to: int or None, created_at: datetime or None):
        self.id = id if id is not None else str(uuid.uuid4())
        self.content = content
        self.user_id = user_id
        self.post_id = post_id
        self.replied_to = replied_to
        self.created_at = created_at if created_at is not None else datetime.now()
