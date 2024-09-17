import os


def function1():
    filepath = r"D:\Nilesh\onlinecourses\python-12\day16\emps.csv"
    with open(filepath, "r") as file:
        text = file.read() # read() arg: num bytes = -1 (default) -- whole file
        print(text)


# function1()


def function2():
    filepath = r"D:\Nilesh\onlinecourses\python-12\day16\emps.csv"
    with open(filepath, "r") as file:
        lines = file.readlines()
        print("lines type :", type(lines)) # list of string
        for line in lines:
            print(line)


# function2()


def function3():
    filepath = r"D:\Nilesh\onlinecourses\python-12\day16\emps.csv"
    with open(filepath, "r") as file:
        for line in file: # read line one by one from file
            print(line)


# function3()


def function4():
    filepath = r"D:\Nilesh\onlinecourses\python-12\day16\emps.csv"
    if os.path.exists(filepath) and os.path.isfile(filepath):
        print("DIR Name: ", os.path.dirname(filepath))
        print("File Size: ", os.path.getsize(filepath))
        print()

        with open(filepath, "r") as file:
            lines = file.readlines()
            print("lines type :", type(lines)) # list of string
            for line in lines:
                print(line)
    else:
        print("Invalid File Path...")


# function4()


def function5():
    filepath = "newfile.txt"
    with open(filepath, "w") as file:
        file.write("hi everyone!\n")
        file.write("writing file in python is simple!\n")
    print("file saved")


# function5()


def function6():
    filepath = "newfile.txt"
    with open(filepath, "w+") as file:
        file.write("hi everyone!\n")
        file.write("writing file in python is simple!\n")
        print("file saved")

        file.seek(0) # file pos is reset to beginning of file
        text = file.read()
        print("File read :", text)


function6()
