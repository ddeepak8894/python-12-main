
# function decorator -- @my_func
def my_func(func):

    def wrapper(*args, **kwargs):
        print(f"before calling func {func.__name__}") # pre-processing
        func(*args, **kwargs)
        print(f"after calling func {func.__name__}") # post-processing

    return wrapper


# decorated function
@my_func
def say_hello(greet, user):
    print(f"{greet}, {user}!")



# closure_func = my_func(say_hello)
# closure_func("Hi", "Nilesh")
# closure_func(greet="Bye", user="Python")

say_hello("Hello", "Python")
# my_func(say_hello)("Hello", "Python")
