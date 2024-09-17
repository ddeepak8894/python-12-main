

def function1():
    num = int(input("enter num1: "))
    den = int(input("enter num2: "))
    res = num / den
        # ZeroDivisionError: division by zero -- if den==0
        # Otherwise: code will work correctly
    print(f"result: {res}")


# function1()


def function2():
    num = int(input("enter num1: "))
    den = int(input("enter num2: "))
    try:
        # statements which may fail
        res = num / den
        print(f"result: {res}")
    except:
        # will execute only when error raised in try block
        print("Error occurred")
    print("function completed.")


# function2()


def function3():
    num = int(input("enter num1: "))
    den = int(input("enter num2: "))
    try:
        # statements which may fail
        res = num / den
        print(f"result: {res}")
    except:
        # will execute only when error raised in try block
        print("Error occurred")
    else:
        # will execute only when NO error raised in try block
        print("Executed successfully!")
    print("function completed.")


# function3()


# a "try" can be associated with multiple except blocks
def function4():
    try:
        # may fail due to wrong input i.e. ValueError
        # or due to divide by zero i.e. ZeroDivisionError
        num = int(input("enter num1: "))
        den = int(input("enter num2: "))
        res = num / den
        print(f"result: {res}")
    except ZeroDivisionError:
        print("Error occurred -- Denominator cannot be zero.")
    except ValueError:
        print("Error occurred -- Input must be numeric int.")


# function4()


def function5():
    try:
        num = int(input("enter num1: "))
        den = int(input("enter num2: "))
        res = num / den
        print(f"result: {res}")
    except ZeroDivisionError as e:
        print("Error occurred :", e) # e.__str__()
    except ValueError as e:
        print("Error occurred :", e.args) # e.args -- exception args
    except Exception as e: # generic except block
        print("Some Error occurred :", e)


# function5()


def function6():
    try:
        # allocate resource e.g. file, db connection, ...
        print("try: code may fail...")
        # exit(0)       # raise SystemExit exception
        return None     # will skip execution of "else" block.
    except:
        # close resource -- if error occurs
        print("except: error handling logic...")
    else:
        # close resource -- if NO error occurs
        print("else: code to execute if no error...")
    finally:
        # close resource -- always execute irrespective of error
        print("finally: code to execute at the end...")


# function6()


def function7():
    # custom/user-defined exception class
    class CustomIndexError(Exception):
        def __init__(self, idx):
            super().__init__("Wrong Index")
            self.__index = idx

        def get_index(self):
            return self.__index

    nums = [22, 88, 11, 44, 0, 33, 66]
    print("nums :", nums)
    try:
        num_idx = int(input("enter num1 index: "))
        den_idx = int(input("enter num2 index: "))
        if num_idx < 0 or num_idx >= len(nums):
            raise CustomIndexError(num_idx)
        if den_idx < 0 or den_idx >= len(nums):
            raise CustomIndexError(den_idx)
        res = nums[num_idx] / nums[den_idx]
        print(f"{nums[num_idx]} / {nums[den_idx]} = {res}")
    except CustomIndexError as e:
        print(e)
        print("Invalid Index: ", e.get_index())
    except (ValueError, ZeroDivisionError):
        print("Wrong Input: Non-numeric input or Zero denominator")


function7()
