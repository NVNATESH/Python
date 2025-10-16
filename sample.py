"""weight = float(input("Enter the weight in Kilograms : "))
pounds = weight * 2.205
print(f"{weight} in pounds is {pounds}")"""

"""for i in range(8,90,3):
    print(i,end=" ,")"""

"""s = "I am From Proddatur"
c = list(s)
print(c)"""

A = (10,8,5,6,98,25)
print("Maximum Number: ",max(A))

def fib(num):
    if num==0 :
        return 0
    elif num==1 :
        return 1
    else :
        return fib(num-2)+fib(num-1)

print("fibanocci Number at 5: ",fib(2))


class car:
    def __init__(self,name,model,year):
        self.name = name
        self.model = model
        self.year = year
    def start(self):
        print(f"{self.name} {self.model} {self.year} -> starting")
    def stop(self):
        print(f"{self.name} {self.model} {self.year} -> stopped")
Car_a = car("Toyato","corolla",2020)
car_b = car("Bmw","R8",2024)
Car_a.start()
Car_a.stop()
Car_b.start()
Car_b.stop()

class animal:
    def sound(self):
        print(f"{self.name} is making some sound.")
class dog(animal):
    def __init__(self,name):
        self.name = name
    def sound(self):
        print(f"{self.name} is barking.")
class cat(animal):
    def __init__(self,name):
        self.name = name
    def sound(self):
        print(f"{self.name} is meowing.")
class bird(animal):
    def __init__(self,name):
        self.name = name
    def sound(self):
        print(f"{self.name} is koo-koo.")
Dog = dog("KS")
Cat = cat("sai")
b = bird("picuu")
Cat.sound()
Dog.sound()
b.sound()

try:
    a = int(input("Enter the first number"))
    b = int(input("Enter the second number"))
    result = a/b
    print(result)
except ZeroDivisionError:
    print("Divison by Zero is not valid")




