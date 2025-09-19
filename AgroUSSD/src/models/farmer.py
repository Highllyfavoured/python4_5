from models import User

# Farmer (inherits user)
class Farmer(User):
    def __init__(self, name, pin):
        super().__init__(self, name, pin)
        self.phone = None
        self.location = None
        self.farm_size = None
        self.primary_crops =None
        self._is_a
