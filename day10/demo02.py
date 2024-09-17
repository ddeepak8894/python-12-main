
# functional programming
def function1():
    nums = [2, 3, 9, 1, 5, 4, 6, 8, 7]
    print("nums =", nums)
    # out = map(ele_op_fn, in)
    sqrs = map(lambda n: n**2, nums)
    # print("sqrs =", list(sqrs))
    # out = filter(ele_cond_fn, in)
    evens = filter(lambda n: n % 2 == 0, sqrs)
    # print("evens =", list(evens))
    # out = sorted(in, key_fn)
    result = sorted(evens, reverse=True)
    print("result =", result)


# function1()


def function2():
    import functools

    nums = [1, 2, 3, 4, 5]
    # result = reduce(agg_fn, inp_eles, initial)
    result = functools.reduce(lambda a, b: a + b, nums, 0)
    print("result: ", result)


# function2()


def function3():
    import functools

    def merge_fn(a, b):
        print(f"{a} + {b} = {a + b}")
        return a + b

    nums = [1, 2, 3, 4, 5]
    # result = reduce(agg_fn, inp_eles, initial)
    result = functools.reduce(merge_fn, nums)
    print("result: ", result)


function3()
