class Student:
    Roll_NO = '24B11CS310'
    Name = 'VENKATA NATESH'
    def display(self):
        Roll_NO = '24B11CS300'
        print("R = ",Roll_NO)
        print("Roll_NO is: ",self.Roll_NO)
        print("Name is : ",self.Name)
s1 = Student()
s1.display()
s2 = Student()
s2.Roll_NO = '24B11CS473'
s2.Name = 'Sateesh'
s2.display()
