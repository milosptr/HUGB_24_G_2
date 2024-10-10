import uuid
class Event:
    """ Event model class """
    def __init__(self,id: str or None, name, date, location, description):
        self.id = id if id is not None else str(uuid.uuid4())
        self.name = name
        self.date = date
        self.location = location
        self.description = description




