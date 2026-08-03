
def test(a, lst1=[1,2]):

    if a not in lst1:
        lst1.append(a)

    return lst1

print(test(10))
print(test(20))

print(test(30, lst1=[4, 5]))

print(test(30))