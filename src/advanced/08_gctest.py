import gc
import sys


class Node:
    def __init__(self, name):
        self.name = name
        self.next = None

    def __repr__(self):
        return f"Node({self.name})"

    def __del__(self):
        print(f"🗑️  {self.name} 被销毁")
# 1. 创建循环引用
print("1. 创建对象...")
a = Node("A")
b = Node("B")
a.next = b
b.next = a

# 2. 查看引用计数
print(f"a 的引用计数: {sys.getrefcount(a) - 1}")  # 2（a本身 + b.next）
print(f"b 的引用计数: {sys.getrefcount(b) - 1}")  # 2（b本身 + a.next）

# 3. 删除外部引用
print("\n2. 删除外部引用...")
del a
del b


# 此时 a 和 b 变成循环引用垃圾，引用计数都是 1

print("\n=== GC 状态查看（不触发回收）===")

# ✅ 正确的：只查看状态，不触发 GC
print(f"各代对象计数: {gc.get_count()}")  # (第0代, 第1代, 第2代)
print(f"各代回收阈值: {gc.get_threshold()}")  # (700, 10, 10)

# 查看详细统计（不触发 GC）
for gen, stat in enumerate(gc.get_stats()):
    print(f"第{gen}代: 已收集={stat['collected']}, 未收集={stat['uncollectable']}")

print("\n=== 手动触发 GC ===")

# ✅ 执行回收，并获取回收的对象数量
collected = gc.collect()  # 会触发完整的标记-清除回收
print(f"回收了 {collected} 个对象")

# 回收后再查看状态
print(f"回收后各代对象计数: {gc.get_count()}")

# 6. 验证对象是否被回收
try:
    print(a)  # 报错：NameError，a 已不存在
except NameError:
    print("✅ a 已被回收")

try:
    print(b)
except NameError:
    print("✅ b 已被回收")