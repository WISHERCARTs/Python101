def multiply_even_numbers(lst):
    product = 1
    found_even = False

    for num in lst:
        if num %2 == 0:
            product *= num
            found_even = True
    if not found_even:
        return -1
    
    return product

n = int(input())

lst = []
print()
for i in range(n):
    lst.append(int(input()))

result = multiply_even_numbers(lst)

print(result)