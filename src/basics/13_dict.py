# 使用大括号 {} 来创建空字典
emptyDict = {}

# 打印字典
print(emptyDict)

# 查看字典的数量
print("Length:", len(emptyDict))

# 查看类型
print(type(emptyDict))

dict1 = dict([('a', '1'), ('b', '2'), ('c', '3') ])
dict2 = dict(a=1, b=2, c=3)

dict1['a'] = 2
dict1['b'] = 3
dict1['c'] = 4

print(dict1)

print(dict1.pop('a'))

# dict1.clear()

print(dict1)

print('*' * 50)
for key, value in dict1.items():
    print(key, value)

print('*' * 50)
for key in dict1.keys():
    print(key,dict1[key])