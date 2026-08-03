import sys

list = [1, 2, 3, 4]

it = iter(list)

for i in it:
    print(i, end="\n")


#or use next(it)
#
# it1 = iter(list)
# while True:
#     try:
#         print(next(it1))
#     except StopIteration:
#         sys.exit()

class MyNumbers:
    def __iter__(self):
        self.i = 1
        return self
    # def __next__(self):
    #     x = self.i
    #     self.i += 1
    #     return x
    def __next__(self):
        if self.i <= 10000:
            i = self.i

            self.i += 1
            return i
        else:
            raise StopIteration
myclass = MyNumbers()
myiter = iter(myclass)
for x in myiter:
  print(x)


def countdown(n):
    while n > 0:
        yield n
        n -= 1


# 创建生成器对象
generator = countdown(5)

# 通过迭代生成器获取值
print(next(generator))  # 输出: 5
print(next(generator))  # 输出: 4
print(next(generator))  # 输出: 3

# 使用 for 循环迭代生成器
for value in generator:
    print(value)  # 输出: 2 1