
a = 20

def test():
    global a
    a = 30
    print(a)

test()
print(a)