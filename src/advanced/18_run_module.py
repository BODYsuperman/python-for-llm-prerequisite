

# import  my_module1 as mm
# print(mm.my_sum(101))
# print(mm.test(10))


from my_module1 import my_sum as sum_calc, test as fact_calc

print(fact_calc(4))

print(sum_calc(100))
import sys

print(sys.path)