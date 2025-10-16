try:
    a = int(input("Enter the first number"))
    b = int(input("Enter the second number"))
    result = a/b
    print(result)
except ZeroDivisionError:
    print("Divison by Zero is not valid")
