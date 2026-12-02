def printt(n):
    if n <= 0:
        return
        
    printt(n - 1)
    print(n)

n = 5
printt(n)