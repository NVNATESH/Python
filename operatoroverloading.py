class point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __add__(self,other): #Overloading +
        print(self.x + other.x,self.y + other.y)
p1 = point(1,2)
p2 = point(3,4)
print(p1 + p2)
