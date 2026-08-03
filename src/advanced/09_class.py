
class Person:

    species = 'human'
    def __init__(self, name):
        self.name = name

#class attribute

print(Person.species)

#Object attribute

p1 = Person('zhansan')
p2 = Person('lisi')
print(p1.species)
print(p2.species)

Person.species = 'mankind'
print(p1.species)
print(p2.species)

p1.species ='man'
print(p1.species) #man
print(p2.species)


Person.species = 'man'
print(p1.species)
print(p2.species)

