class MyCar:

    def __init__(self, name, price, type_name):
        self.brand = name
        self.price = price
        self.type_name = type_name

    def run(self):
        print(f'The car {self.brand} can run')

    def __str__(self):
        return f'The car brand is {self.brand}, price is {self.price}, type_name is {self.type_name}'


    def __del__(self):
        print(f"start deleting Obejct {MyCar.__name__}")
c1 = MyCar('Mercedes', 2100000, 'wagon')
c1.run()
print(c1)

del c1

import gc
import sys


class Node:
    def __init__(self, name):
        self.name = name
        self.next = None

    def __repr__(self):
        return f"Node({self.name})"

    def __del__(self):
        print(f"🗑️  {self.name} 被销毁")

