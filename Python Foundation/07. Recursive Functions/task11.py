def sum_list(arr):
    if len(arr) == 0:
        return 0

    return arr[0] + sum_list(arr[1:])


arr = [2, 4, 6, 8, 10]

print(sum_list(arr))