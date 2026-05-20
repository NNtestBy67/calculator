import random
import time

def bubble_sort(arr):
    count = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n-1-i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                count += 1
    return arr

test_mas = [10, 6, 3, 7, 9, 0, 3, 4, 66, 0, 2, 3, 4, 5, 6, 9, 9]
print(test_mas)
print(bubble_sort(test_mas.copy()))
print(bubble_sort(test_mas.copy()))

