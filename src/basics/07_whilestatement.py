#!/usr/bin/env python3

n = 100

sum = 0
counter = 1
while counter <= n:
    if(counter % 2 == 1):

        sum += counter
    counter += 1

print("1 到 %d 之和为: %d" % (n, sum))

for x in range(6):
  print(x)
else:
  print("Finally finished!")

i = 1

while i <= 9:
    j:int = 1
    while j <= i:
        print(f'{j} * {i} = {j * i}', end= '\t')
        j += 1

    i += 1

    print()

for i in range(1, 10):
    for j in range(1, i+1):
        print(f'{i} * {j} = {i * j}', end='\t')
    print()