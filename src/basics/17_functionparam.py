
#required parameter
# !/usr/bin/python3

# 可写函数说明
def printme(str):
    "打印任何传入的字符串"
    print(str)
    return


# 调用 printme 函数，不加参数会报错
#printme()


# 可写函数说明
def printme(str):
    "打印任何传入的字符串"
    print(str)
    return


# 调用printme函数
printme(str="new york")

#default parameters with default value must add at the end of the params
def printinfo(name, age=35):
    "打印任何传入的字符串"
    print("名字: ", name)
    print("年龄: ", age)
    return


# 调用printinfo函数
printinfo(age=15, name="runoob")
print("------------------------")
printinfo(name="runoob")

'''
*args : argument
**kwargs : keyword argument
'''

# 创建一个元组
my_tuple = ([1, 2], 10, "hello")

print("=== 元组内容 ===")
print(f"my_tuple: {my_tuple}")
print(f"my_tuple 地址: {id(my_tuple)}")

print("\n=== 每个元素的地址 ===")
print(f"my_tuple[0] 地址: {id(my_tuple[0])}")  # 列表的地址
print(f"my_tuple[1] 地址: {id(my_tuple[1])}")  # 整数的地址
print(f"my_tuple[2] 地址: {id(my_tuple[2])}")  # 字符串的地址

print("\n=== 元素实际存储的值 ===")
# 元组的槽位存储的是地址，通过地址找到实际对象
print(f"my_tuple[0] 指向: {my_tuple[0]}")
print(f"my_tuple[1] 指向: {my_tuple[1]}")
print(f"my_tuple[2] 指向: {my_tuple[2]}")


"""
① 位置参数（必填）
    ↓
② 默认参数（有默认值）
    ↓
③ *args（不定长位置参数）
    ↓
④ 强制关键字参数（在 * 后面）
    ↓
⑤ **kwargs（不定长关键字参数）
"""
def test1( intit_sum= 10, *args)->int:
    print(type(args))
    if(args):
        return intit_sum + sum(args)
    return intit_sum
print(test1(100, 2, 1))

def test2(intit_sum= 10, **kwargs)->int:
    print(type(kwargs))
    for key, value in kwargs.items():
        print(f'name: {key}, value: {value}')

    return intit_sum + sum(kwargs.values())


my_dict = {'x': 10, 'y': 20}
print(test2(**my_dict))  # 40