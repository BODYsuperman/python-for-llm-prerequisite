
try:
    f = open('abc.txt')
    s = f.readline()
    num = int(s.strip())
    print(num)
except Exception as e:
    print(e)
