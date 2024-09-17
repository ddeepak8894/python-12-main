
import re


def function1():
    text = "this is a sweet biscuit"
    pattern = "is"
    m = re.search(pattern, text)
    if m:
        print("pattern found in text")
        print("match --", m)
    else:
        print("pattern not found in text")


# function1()


def function2():
    text = "this is a sweet biscuit"
    pattern = "is"

    match_list = re.findall(pattern, text)
    print("all matches :", match_list)

    matches = re.finditer(pattern, text)
    for m in matches:
        print(m, " | start:", m.start(), "| end:", m.end(), "| match:", m.group())


# function2()


def function3():
    phone = input("enter phone: ")
    pattern = r"^\d{10}$"
    if re.search(pattern, phone):
        print("Valid phone number")
    else:
        print("Invalid phone number")


# function3()


def function4():
    text = "/" # you can input from user
    pattern = r"[\+\-\*/%]"
    if re.search(pattern, text):
        print("input is an operator")
    else:
        print("input is not an operator")


# function4()


def function5():
    text = "wow,this is amazing, isn't it?"
    pattern = r"[\?, ]"
    parts = re.split(pattern, text)
    print("parts =", parts)


# function5()


def function6():
    text = "wow,this is amazing, isn't it?"
    pattern = r"[\?,']"
    newtext = re.sub(pattern, "$", text)
    print("original text :", text)
    print("modified text :", newtext)


# function6()


def function7():
    text = "James,65,London,5.11"
    pattern = r"(\w+),(\d+),(\w+),(\d\.\d{1,2})"
    # re.match() will match from beginning of text
    # re.search() will search anywhere in the text
    m = re.match(pattern, text)
    if m:
        print("Match Found.")
        for gr in m.groups():
            print(gr)
    else:
        print("Not Matched.")


function7()
