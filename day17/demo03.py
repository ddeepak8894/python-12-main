from contextlib import contextmanager

# with statement is associated with contextmanager.
# context manager can be created in one of the following ways.
#   1. function() with @contextmanager decorator    ***
#   2. class with __enter__() and __exit__() method


@contextmanager
def create_list():
    # create a list and init it
    names = ["Nilesh", "Devendra", "Rohan", "Ketan", "Amit"]
    print("names list is created...")
    # return list
    yield names
    # delete all items after using list
    names.clear()
    print("names list is destroyed...")


with create_list() as names:
    print(names)
