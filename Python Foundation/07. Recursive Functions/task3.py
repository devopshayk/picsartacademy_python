def power_num(n, ast):
    if ast == 0:
        return 1

    return n * power_num(n, ast - 1)

print(power_num(2, 5))