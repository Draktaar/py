class calculator:
    'Construct a calculator'

    def __init__(self, lst):
        'Initialize a calculator'
        self.lst = lst

    def __add__(self, other) -> None:
        self.lst = [x + other for x in self.lst]
        print(self.lst)

    
    def __mul__(self, other) -> None:
        self.lst = [x * other for x in self.lst]
        print(self.lst)

    def __sub__(self, other) -> None:
        self.lst = [x - other for x in self.lst]
        print(self.lst)

    def __truediv__(self, other) -> None:
        try:
            self.lst = [x / other for x in self.lst]
            print(self.lst)
        except ZeroDivisionError as e:
            print(f"{type(e).__name__}: {e}")