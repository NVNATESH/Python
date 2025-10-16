try:
    num = int(input("Enter a number: "))
    print(f"You entered: {num}")
except ValueError:
    print("That's not a valid number! Please enter an integer.")

print("Program continues after the try-except block.")
try:
    num = int(input("Enter a number: "))
    print(f" You entered: {num}")
except ZeroDivisionError:
    print("Cannot divide by zero!")
