# User Management System
# Farmer Registration: Name, phone, location, farm size, primary crops
# User Authentication: PIN-based login system
# Profile Management: Update contact information and farming details

from abc import ABC, abstractmethod

# farmer registration 
class User(ABC):
    def __init__(self, name, pin):
        self.name = name
        self._pin = pin
        return f"Name of farmer is {self.name}"
    
    @abstractmethod
    def update_contact_details(self, phone):
        pass
    @abstractmethod
    def update_farming_details(self, location, farm_size, primary_crops):
        pass
    @abstractmethod
    def login(self, pin):
        pass