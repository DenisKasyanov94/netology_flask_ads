from datetime import datetime

class Advertisement:
    def __init__(self, id, title, description, owner):
        self.id = id
        self.title = title
        self.description = description
        self.creation_date = datetime.now()
        self.owner = owner

advertisements = {}
next_id = 1

def get_next_id():
    global next_id
    current_id = next_id
    next_id += 1
    return current_id