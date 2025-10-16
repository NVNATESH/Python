def fib(num):
    if num<=0:
        return "Invalid Number"
    elif num<=2:
        return num-1
    else:
        return fib(num-1)+fib(num-2)
num = int(input("Enter the Position of the fibonacci"))
print(fib(num))

