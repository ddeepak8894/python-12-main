

class logger:
    def __init__(self, logfilepath="applog.txt"):
        self.logfile = logfilepath # "applog.txt"

    def __call__(self, func):
        def wrapper(*args, **kwargs):
            # pre-processing
            from datetime import datetime
            try:
                with open(self.logfile, "a") as file:
                    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S => ")
                    file.write(now + func.__name__ + "() calling.\n")
            except:
                pass
            ret = func(*args, **kwargs)
            # post-processing
            return ret
        return wrapper


@logger()
def say_hello():
    print("hello, world!")


say_hello()
