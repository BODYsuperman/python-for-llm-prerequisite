
class Parent(object):

    def __init__(self, name, *args, **kwargs):
        self.name = name
        print('parent init executed')

    def say_hi(self):
        print('parent say hi')

class Child1(Parent):
    def __init__(self, name, age, *args, **kwargs):

        super().__init__(name, *args, **kwargs)
        self.age = age
        print('child1 init executed')
    def say_hi(self):
        print('child1 say hi')

class Child2(Parent):
    def __init__(self, name, sex, *args, **kwargs):
        super().__init__(name, *args, **kwargs)
        self.sex = sex
        print('child2 init executed')

    def say_hi(self):
        print('child2 say hi')

class GrandChild(Child1, Child2):
    def __init__(self, name, age, sex, *args, **kwargs):
        super().__init__(name, age, sex)
        print('grandchild init executed')



print(f'MRO order is {GrandChild.__mro__}')
gs = GrandChild('alan', 34, 'male')
gs.say_hi()