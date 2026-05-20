

h = int(input())
def linear_count(target, arr):
    count = 0
    for i in range(len(arr)):
        if arr[i] == target:
            count += 1
    return count

test = [1, 531, 15, 10, 15, 15]
print(linear_count(h, test))


