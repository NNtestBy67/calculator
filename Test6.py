import time
import random

from Test3 import bubble_sort
from Test4 import select_sort

n_list = [1000, 10000, 100000]
f_list = [select_sort, bubble_sort, sorted]
r_list = [[], [], []]
arr = r_a(n)

for i in n_list:
    for f in f_list:
        start_time = time.time()
        f(arr)
        end_time = time.time()
        ex_time = end_time - start_time
        r_list[ii].append()

print(f'Время выполнения: {ex_time} секунд')