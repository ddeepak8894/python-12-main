import os


def function1():
    print("OS Name: ", os.name) # nt=Windows, posix=UNIX/Linux
    print("OS Environment Variable: ", os.environ)
    print("OS UserName: ", os.environ["USERNAME"])


# function1()


def function2():
    dirpath = r"D:\Nilesh\onlinecourses\python-12\day16"
    items = os.listdir(dirpath)
    for item in items:
        print(item)
    print()

    drives = os.listdrives()
    for drive in drives:
        print("Drive :", drive)


# function2()


def function3():
    dir = os.getcwd()
    print("Current Directory :", dir)
    os.chdir("..") # go to parent directory
    dir = os.getcwd()
    print("Current Directory :", dir)


# function3()


def function4():
    from subprocess import Popen
    executable_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    url = "http://sunbeaminfo.in"
    p = Popen([executable_path, url])
    status = p.wait()      # 0=success, non-0=failure
    print("Program Exit Status :", status)

function4()
