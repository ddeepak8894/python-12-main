
class StudIter:
    def __init__(self, studlist):
        self.pos = 0
        self.studlist = studlist

    def __iter__(self):
        return self

    def __next__(self):
        if self.pos >= len(self.studlist):
            raise StopIteration()
        cur = self.studlist[self.pos]
        self.pos += 1
        return cur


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

    def __iter__(self):
        return StudIter(self.__studlist)


sch = School()
sch.add_student("Sakshi", 87)
sch.add_student("Soham", 87)
sch.add_student("Prisha", 85)
sch.add_student("Madhura", 90)
# sch.display()

itr = iter(sch)     # internally calls sch.__iter__()
print("1st student :", next(itr))       # internally calls itr.__next__()
print("2nd student :", next(itr))       # internally calls itr.__next__()
print("3rd student :", next(itr))       # internally calls itr.__next__()
print("4th student :", next(itr))       # internally calls itr.__next__()
# print("5th student :", next(itr))       # raise StopIteration error
print()

print("traverse using for each loop:")
for stud in sch:
    print(stud)
