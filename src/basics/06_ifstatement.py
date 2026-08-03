# !/usr/bin/python3

age = int(input("请输入你家狗狗的年龄: "))
print("")
if age <= 0:
    print("你是在逗我吧!")
elif age == 1:
    print("相当于 14 岁的人。")
elif age == 2:
    print("相当于 22 岁的人。")
elif age > 2:
    human = 22 + (age - 2) * 5
    print("对应人类年龄: ", human)


num = int(input('please input a number: '))
result = f'nums {num} is an even number ' if num % 2 == 0 else f'nums {num} is odd number'

print(result)

### 退出提示
input("点击 enter 键退出")