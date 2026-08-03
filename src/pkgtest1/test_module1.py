
__all__ = ['fact_calc']

def fact_calc(n):
    if n == 1:
        return 1
    else:
        return n * fact_calc(n-1)

def sum_calc(n):
    pass