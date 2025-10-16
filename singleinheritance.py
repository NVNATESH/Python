class animal:
    def sound(self):
        print("Animal Sound")
class Dog(animal):
    def bark(self):
        print("Bark")
d = Dog()
d.sound()
d.bark()
