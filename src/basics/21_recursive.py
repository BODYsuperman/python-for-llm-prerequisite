

def factorial(n:int)->int:
    #ending condition else will stack overflow
    if n == 1:
        return 1
    return n * factorial(n-1)



print(factorial(100))