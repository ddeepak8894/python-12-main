import math


class Circle:
    def __init__(self, radius):
        self.__radius = radius

    def calc_area(self):
        return math.pi * self.__radius * self.__radius

    def calc_peri(self):
        return 2 * math.pi * self.__radius

    def __eq__(self, other):
        return self.calc_area() == other.calc_area()


class Square:
    def __init__(self, side):
        self.__side = side

    def calc_area(self):
        return self.__side * self.__side

    def calc_peri(self):
        return 4 * self.__side

