def select_sort(arr):
    for i in range(len(arr)):
        min_index = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i],arr[min_index] = arr[min_index], arr[i]
    return arr

test_mas = [10, 6, 3, 7, 9, 0, 3, 4, 66, 0, 2, 3, 4, 5, 6, 9, 9]
print(test_mas)
print(select_sort(test_mas.copy()))