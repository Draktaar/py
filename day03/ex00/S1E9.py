from abc import ABC, abstractmethod

class Character(ABC):
    'Construct a character'
    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        'Initialize the character'
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        'Makes a character die'
        self.is_alive = False
    

class Stark(Character):
    'Construct Stark from Character'
    def __init__(self, first_name, is_alive=True):
        'Initialize a Stark character'
        super().__init__(first_name, is_alive)
