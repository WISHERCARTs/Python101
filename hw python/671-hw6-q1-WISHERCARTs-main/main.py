while True:
    n = int(input())
    if 1<n<1000:
        break

count = 0 
for x in range(2,n+1):
    check_prime = True
    for y in range(2,x):
        if x%y==0:
            check_prime = False
            break
    if check_prime:
        print(x,'',end='')
        count += 1

print()
print('Total prime numbers:',count)