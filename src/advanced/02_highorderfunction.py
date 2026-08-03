
def test(a, b ,f):
    return f(a) + f(b)

print(test(1, 2, abs))



print(test(1, 2, lambda x: x ** 2))




def test2(*args):

    """
    The return function should be enclosed in parentheses,
    The returned result is directly good.
    The closure is designed for delay,
    It's not too late to calculate when calling.
    """
    def sum_nums():
        return sum(args)
    return sum_nums

f = test2(1, 2,3)

#  It's not too late to calculate when calling.
#  very flexible and can call at any time you need
print(f())
