
class Parent(object):
    def __init__(self, name):
        self.name = name
        print(f'parent name: {self.name}')
        print(f'parent init is executed')

    def sayHello(self):
        print(f'Hello {self.name}')


class Child(Parent):

    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
        print(f'son age: {self.age}')
        print(f'son init is executed')

    def sayHello(self):
        print(f'Hello World {self.name}')


s1 = Child('S1', 23)

s1.sayHello()
