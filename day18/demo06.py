
# simple generator that produces 3 values -- 1, 2, 3
def simple_gen():
    print("before one")
    yield 1
    print("before two")
    yield 2
    print("before three")
    yield 3
    print("before return")


print("using for loop: ")
for n in simple_gen():
    print(n)

print("\nusing next(): ")
gen = simple_gen()
print(next(gen))    # 1
print(next(gen))    # 2
print(next(gen))    # 3
print(next(gen))    # raise StopIteration error