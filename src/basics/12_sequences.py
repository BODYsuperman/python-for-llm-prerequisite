""""
+ for concatenating two sequences
+= concatenating two sequences  and then assign to a variable

* duplicate new generated sequences for some times

*= duplicate new generated sequences for some times and then assign to a variable
"""

s1 = 'abc' + 'def'

lst = [100]

ls2 = lst + [1, 1.34, 'abc']

lst += [1, 1.34, 'abc']

print("*" * 50)
print(lst * 50)
print(lst)

a1 = (-100, 200)

print(10 in a1)
print(10 not in a1)

# return is the initial number
print(max(a1, key=abs))
print(max(a1))

print(min(a1, key=abs))
print(min(a1))
print(max('helloworld'))
