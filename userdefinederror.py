class Fault(Exception):
    pass
def number(num):
    if num<0:
        raise Fault("See number what you are typing!!")
    else:
        print("Number is valid.")
try:
    num = int(input("Enter the positive number: "))
    number(num)
except Fault as e:
    print(f"Error: {e}")
