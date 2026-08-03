
#1
import  math

print(math.log2(8))

#2

from math import *
print(log2(8))

#3

from math import log2, log10

print(log2(8))
print(log10(100))

#4 alias or conflict with you module

import multiprocessing as mp

#5

from math import  log2 as lg2
print(lg2(8))