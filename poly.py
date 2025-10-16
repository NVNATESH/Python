class dog:
    def sound(self):
        return "Woof!"
class Cat:
    def sound(self):
        return "Meow!"

for animal in [dog(),Cat()]:
    print(animal.sound())
