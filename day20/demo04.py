from datetime import datetime


# decorator
def log_func(func):
    def wrapper(*args, **kwargs):
        # pre-processing
        with open("applog.txt", "a") as file:
            file.write(f"{func.__name__}() calling at {datetime.now()}\n")
        ret = func(*args, **kwargs)
        # post-processing
        with open("applog.txt", "a") as file:
            file.write(f"{func.__name__}() called at {datetime.now()}\n")
        return ret

    return wrapper


@log_func
def add(x, y):
    return x + y


@log_func
def say_hello(user):
    print(f"say_hello(): Hello: {user}")


add(22, 7)
say_hello("Nilesh")
add(5, 8)
say_hello("Python")
