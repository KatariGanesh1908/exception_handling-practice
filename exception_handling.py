try:
    a = int(input("enter the value of a:"))
    b = int(input("enter the value of b:"))
    c = a / b
    print(f"value of a is {a} and value of b is {b} = {c}")
    
except ZeroDivisionError:
    print("secont input doesn't allow the value zero")
    
except ValueError:
    print("the value that u entered is not a integer")
else:
    print("Result:",c)
finally:
    print("programme executed successfully")