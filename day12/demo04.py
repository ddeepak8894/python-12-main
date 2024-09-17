
# aggregation

class Student:
    def __init__(self, roll, name, marks):
        self.__roll = roll
        self.__name = name
        self.__marks = marks

    def __str__(self):
        return f"roll={self.__roll}, name={self.__name}, marks={self.__marks}"


class School:
    def __init__(self):
        self.__studlist = []

    def add_student(self, name, marks):
        roll = len(self.__studlist) + 1
        st = Student(roll, name, marks)
        self.__studlist.append(st)

    def display(self):
        for st in self.__studlist:
            print(st)


sch = School()
sch.add_student("Sakshi", 87)
sch.add_student("Soham", 87)
sch.add_student("Prisha", 85)
sch.add_student("Madhura", 90)
sch.display()
