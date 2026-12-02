def num_count(n):
    if n == 0:
        return n

    return 1 + num_count(n // 10)


n = 50298
print(num_count(n))