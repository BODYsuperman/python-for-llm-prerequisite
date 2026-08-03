list1 = []                     # empty list
list2 = [1, 2, 3]              # initialize with numbers
list3 = list(range(5))         # [0, 1, 2, 3, 4]
list4 = [x*2 for x in range(3)]

lst = [12, 'ab', 3.14, [1, 2, 3]]

print(list1)
print(list2)
print(list3)
print(list4)

print(lst.count(12))
print(lst.index('ab'))
print(len(lst))

lst.append('hello')
print(lst)


lst.extend('world')
print(lst)

lst.insert(1, 'world')
print(lst)

lst.pop()
print(lst)

lst.pop(1)
print(lst)

lst.reverse()
print(lst)
