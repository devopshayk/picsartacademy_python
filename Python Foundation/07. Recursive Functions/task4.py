def sum_nums(n):
    if n < 10:
        return n
    
    return n % 10 + sum_nums(n // 10)

n = 4827
print(sum_nums(n))