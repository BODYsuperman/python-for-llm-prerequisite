def test(x:int, y:int)->tuple[int, int]:
    x2 = x**2
    y2 = y**2

    return x2,y2


result = test(10, 20)

r1, r2 = test(10, 20)
print(result, type(result))
