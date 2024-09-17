
class Cube:
    def __init__(self, side):
        self.__side = side

    def calc_volume(self):
        return self.__side * self.__side * self.__side

    def calc_surfacearea(self):
        return 6 * self.__side * self.__side

