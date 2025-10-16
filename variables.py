class student:
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no
        print("Inside Constructor:")
        print("Name:",self.name)
        print("RollNumber:",self.roll_no)
    def update_marks(self,marks):
        self.marks = marks
        print("\nInside Instance method:")
        print(f"{self.name}'s Marks Updated to:",self.marks)
s1 = student("NATESH",310)
print("\nOutside of class:")
print("Name(before):",s1.name)
s1.name = "VENKATA"
print("Name(After):",s1.name)
s1.update_marks(80)
print("Marks(outside):",s1.marks)
