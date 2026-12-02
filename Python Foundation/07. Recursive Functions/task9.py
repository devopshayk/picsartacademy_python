def binary_search(arr, target, left, right):
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid

    if arr[mid] > target:
        return binary_search(arr, target, left, mid - 1)

    return binary_search(arr, target, mid + 1, right)


arr = [1, 3, 5, 7, 9, 11, 13, 15]
target = 9

print(binary_search(arr, target, 0, len(arr) - 1))