from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    'Construct the King'

    def __init__(self, first_name, is_alive=True):
        'Initialize the King'
        super().__init__(first_name, is_alive)

    def get_eyes(self):
        'Get eyes color'
        return self.eyes

    def set_eyes(self, color):
        'Set eyes color'
        self.eyes = color

    x = property(get_eyes, set_eyes)

    def get_hairs(self):
        'Get hairs color'
        return self.hairs

    def set_hairs(self, color):
        'Set hairs color'
        self.hairs = color

    y = property(get_hairs, set_hairs)
