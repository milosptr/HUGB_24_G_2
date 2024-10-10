class Event:
    """ Event model class """
    def __init__(self,id, name, date, location, description):
        self.id: str or None
        self.name = name
        self.date = date
        self.location = location
        self.description = description


