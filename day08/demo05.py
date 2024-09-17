
# string -- sequence of chars

# string literals
def function1():
    str1 = 'In Single Quotes'
    str2 = "In Double Quotes"
    str3 = """In Triple Quotes
    Such string can be single line or
    a multiline string."""
    print("str1 :", str1)
    print("str2 :", str2)
    print("str3 :", str3)


# function1()


# special chars in string -- escape sequences
#   \n -- newline
#   \t -- tab
#   \b -- backspace
def function2():
    str1 = "Hello\nWorld" # \n is newline
    print("str1 :", str1)
    str2 = "Hello\\nWorld" # \\ will be considered as \
    print("str2 :", str2)
    str3 = r"Hello\nWorld" # raw string literal -- each char considered as it is (no special meaning)
    print("str3 :", str3)


# function2()


# string traversal
def function3():
    s1 = "SUN"
    print("s1 =", s1) # prints whole string
    for x in s1: # access char one by one from string
        print("s1 char =", x)
    for i in range(len(s1)): # access char one by one from string using index
        print("s1[i] char =", s1[i])


# function3()


# string slicing is same as list slicing
# count() and index() -- same as list
def function4():
    string = "0123456789"
    print("string[2:5] =", string[2:5]) # "234"
    print("string[::2] =", string[::2]) # "02468"
    print("string[1::2] =", string[1::2])  # "13579"
    print("string[-5:-2] =", string[-5:-2])  # "567"
    print("string[::-1] =", string[::-1]) # "9876543210"


# function4()


# string is immutable
def function5():
    s1 = "sunBeam infoTech"
    s2 = s1.upper()
    print("s1 =", s1) # "SunBeam infoTech" (original string not modified)
    print("s2 =", s2) # "SUNBEAM INFOTECH"
    s3 = s1.lower()
    print("s3 =", s3) # "sunbeam infotech"
    s4 = s1.title()     # First letter of each word cap, and rest all small
    print("s4 =", s4)   # "Sunbeam Infotech"
    s5 = s1.capitalize() # First letter of string cap, and rest all small
    print("s5 =", s5)   # "Sunbeam infotech"
    s6 = s1.swapcase()  # invert case of each char
    print("s6 =", s6)   # "SUNbEAM INFOtECH"


# function5()


def function6():
    s1 = "this is a biscuit"
    s2 = s1.replace("is", "**")
    print("s1 =", s1)
    print("s2 =", s2)

    s3 = "wow! this one is amazing, isn't it?"
    tbl = str.maketrans({
        "!": ".",
        ",": ".",
        "?": "."
    })
    s4 = s3.translate(tbl)
    print("s3 =", s3)
    print("s4 =", s4)


function6()
