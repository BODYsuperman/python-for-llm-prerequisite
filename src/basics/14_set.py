basket = {'apple', 'orange', 'apple', 'pear', 'orange', 'banana'}
print(basket)

print('orange' in basket)

print('crabgrass' in basket)

a = set('abracadabra')

b = set('alacazam')

a.add('banana')

a.remove('banana')
print(a)
print(b)
print(a)

print(b)

# difference in a not b
print(a - b)


#union
print( a | b)

#intersection
print(a & b)

# ymmetric difference= (A ∪ B) - (A ∩ B)
print(a ^ b)