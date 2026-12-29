# ZeroDivisionError
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")


# TypeError
try:
    print(10 + "20")
except TypeError:
    print("Invalid data type")


# ValueError
try:
    print(int("hello"))
except ValueError:
    print("Invalid integer value")


# IndexError
try:
    a = [10, 20, 30]
    print(a[10])
except IndexError:
    print("Invalid list index")


# KeyError
try:
    a = {1: 20}
    print(a[2])
except KeyError:
    print("Dictionary key not found")


# NameError
try:
    print(x)
except NameError:
    print("Variable is not defined")


# Tuple TypeError
try:
    a = (10, 20, 30)
    a[0] = 100
except TypeError:
    print("Tuple cannot be modified")


#Set KeyError
try:
    a = {10, 20, 30}
    a.remove(50)
except KeyError:
    print("Element does not exist in set")

