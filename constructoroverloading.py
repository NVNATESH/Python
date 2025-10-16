class student:
    def __init__(self,*name,**age):
        if name and age:
            print(f"Name:{name} Age:{age}")
        elif name:
            print(f"Name: {name}")
        else:
            print("No details")
s1 =student()
s2 = student("Natesh")
s3 = student("Venkata",40)
s4 = student("Venkata Natesh","CSE-7",40,24)
