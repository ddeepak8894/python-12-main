
def my_sequence_fn():
    num = 0
    while True:
        num += 1
        return num


n = my_sequence_fn()
print("type of n :", type(n)) # int
print("value :", n)     # 1
print()


# generator function -- infinite sequence
def my_sequence_gen():
    num = 0
    while True:
        num += 1
        yield num


gen = my_sequence_gen()
print("type of gen :", type(gen)) # <class 'generator'>
print("members of gen :", dir(gen)) # [ '__class__', '__iter__', '__next__', ... ]

# infinite loop
# for n in gen:
#     print(n)

for n in gen:
    if n >= 10:
        break
    print(n)
