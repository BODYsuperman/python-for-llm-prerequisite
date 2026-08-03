from turtledemo.chaos import line

with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)



with open("test.txt", "r", encoding="utf-8") as f:
    lines = [line.rstrip("\n") + " world\n" for line in f]

with open("test.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)

