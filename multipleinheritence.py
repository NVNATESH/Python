class A:
    def methodA(self):
        print("Method A")
class B:
    def methodB(self):
        print("Method B")
class C(A,B):
    def methodC(self):
        print("Method C")
c = C()
c.methodA()
c.methodB()
c.methodC()
