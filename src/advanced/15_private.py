

class Animal(object):

    __name = 'animal'

    def __init__(self, color):
        self.__color = color


    def __eat(self):
        print('Animal is Eating')

    def set_color(self, new_color):
        self.__color = new_color

class Dog(Animal):
    pass


d  = Dog('red')
# can't access private attribute and method