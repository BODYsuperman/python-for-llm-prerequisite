
class Person:

    def __init__(self,name):
        self.name = name

    def eat(self):
        print(f'{self.name} is eating')

    @classmethod
    def work(cls, other):
        print('class name '+ cls.__name__)
        print(other)
        print('everyone is working')

    @staticmethod
    def run():
        print('everyone is running')


p1 = Person('John')
p1.eat()

p1.work('a')
Person.work('b')

p1.run()
Person.run()


