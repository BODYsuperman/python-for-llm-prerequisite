
#map

res = map(lambda n:n**2, [1, 2, 3, 4, 5, 6, 7])

print(res)

print(list(res))


#reduce
from functools import reduce

res1 = reduce(lambda x,y: x+y, [1, 2, 3], 10)

print(res1)


str1 = 'hello world flask django fastapi hello world'
lst1 = str1.split(' ')

print(lst1)

new_list = list(map(lambda x: {x:1}, lst1))

print(new_list)

def func(dict1, dict2):

    key = list(dict2.items())[0][0]
    value = list(dict1.items())[0][1]


    dict1[key] = value + dict2.get(key, 0)
    return dict1

print(reduce(func, new_list))

print(reduce(func,map(lambda x: {x:1}, str1.split(' ')) ))

lst = [1, 2, 3, 4, 5, 6, 7]

print(list(filter(lambda x:x%2==0, lst)))


lst2 = [

    {'name': 'zhangsan', 'age': 25},
    {'name': 'lisi', 'age': 35},
    {'name': 'lisi', 'age': 21},
    {'name': 'lisi1', 'age': 25},
]

print(sorted(lst2, key=lambda x: x['age'], reverse=True))