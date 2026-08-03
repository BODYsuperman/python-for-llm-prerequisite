from pickle import OBJ


class Animal:
    name = 'animal'

    def say(self):
        print('animal can shout')

class Dog(Animal):

    def __init__(self, name, breed):
        super().__init__(name)  # 调用父类构造
        self.breed = breed

    def guard(self):
        print('dog can guard the house')

d = Dog()
d.guard()

print(d.name)
d.guard()

print(isinstance(d, Dog))
print(isinstance(d, Animal))

#false
print(issubclass(Animal, Dog))

#true child parent
print(issubclass(Dog, Animal))

print(isinstance(Dog, object))
print(isinstance(Animal, object))