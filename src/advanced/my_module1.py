

def my_sum(n):
    total = 0
    for i in range(1,n+1):
        total += i
    return total

def test(n:int)->int:
    if n == 1:
        return 1
    else:
        return n * test(n-1)


#current select file running port if import as module won't execute this line!
if __name__ == '__main__':
    print(test(4))
    print(my_sum(100))