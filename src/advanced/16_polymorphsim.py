
class Animal(object):
    def say(self):
        pass

class Dog(Animal):
    def say(self):
        print('I am a dog.')

class Cat(Animal):
    def say(self):
        print('I am a cat.')


def test(obj):
    obj.say()
test(Dog())
test(Cat())