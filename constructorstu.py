class student:
    def __init__(self,x,y,z):
        self.name = x
        self.rollno = y
        self.marks = z
    def display(self):
        print("student Name:{}\nRollno:{}\nMarks:{}".format(self.name,self.rollno,self.marks))
s1 = student("NATESH",0o123,90)
s1.display()
s2 = student("VENKATA",300,91)
s2.display()
