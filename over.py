class student:
    def __init__(self,**age):
        if age:
            print(f"Age:{age}")
            print(type(self))
        else:
            print("No details")
s1 =student()
s2 = student(name="Natesh")
s3 = student(Venkata = "40")
s4 = student(VenkataNatesh = "CSE-7",n40="24")

