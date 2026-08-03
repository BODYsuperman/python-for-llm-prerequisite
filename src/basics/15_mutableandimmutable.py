

#immutable
s1 = 'banana'
print(id(s1))

s1 = 'saa'
print(id(s1))



#mutable
lst = [1, 2]
print(id(lst))

lst.append(3)
print(id(lst))