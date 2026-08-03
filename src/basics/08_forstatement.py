

# generator range(1, 10)

sum = 0
for n in range(101):
    if(n % 2 == 1):
        sum += n
print(sum)


for n in range(101):
    if(n % 2 == 0):
        continue
    sum += n
print(sum)