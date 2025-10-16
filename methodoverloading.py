class student:
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll
    def __eq__(self,other):
        return self.name == other.name
s1 = student("Venkata",101)
s2 = student("Natesh",101)
print(s1==s2)
