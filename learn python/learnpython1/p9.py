def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(4))

def k(x):
    if x == 0:
        return 1
    return 2* k(x-1)

print(k(5))