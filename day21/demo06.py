
def __init__(self):
    self.name = "Nilesh"
    self.age = 41


def display(self):
    print(f"Name: {self.name}, Age: {self.age}")


Person = type("Person", (), {'__init__': __init__, 'display': display})
p1 = Person()
p1.display()

