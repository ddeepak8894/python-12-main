
# Infinite Iterator -- without StopIteration error
class MySequence:
    def __init__(self):
        self.num = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.num += 1
        return self.num

seq = MySequence()
# infinite loop
# for n in seq:
#     print(n)

for n in seq:
    if n >= 10:
        break
    print(n)    # __next__() called 9 times
