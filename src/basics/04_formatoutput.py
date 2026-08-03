import time
from decimal import Decimal

for i in range(101): # 添加进度条图形和百分比
    bar = '[' + '=' * (i // 2) + ' ' * (50 - i // 2) + ']'
    print(f"\r{bar} {i:10}%", end='', flush=True)
    time.sleep(0.05)
print()

my_name = 'alex'
my_age = 20

my_city = 'beijing'

print('My name is %s' %my_name)
print('My age is %d' %my_age)

print('My name is %s,, my age is %d, my city is %s' %(my_name, my_age, my_city))

my_money = 99999

print('my money is: %6d' %my_money)
print('my money is: %d' %my_money)


#accurate to one decimal place, round off
print('%.1f' %my_money)

num2 = 22.345

print('%.2f' %num2)

Decimal('22.345')
print(Decimal(str(num2)).quantize(Decimal('0.00'), rounding='ROUND_HALF_UP'))


#second way to format

print(f'My name is {my_name},, my age is {my_age}, my city is {my_city}' )


# command + alt + enter :  line breaks upwards

# command + Y: delete lines

# command + shift + F: find in files