while True: 
    n = int(input())
    if n > 1 and n%2 == 1:
        break

for i in range(n):
    for j in range(n):
        if j==0 or j==(n-1) or i+j==n-1 or i==j:
            print('*',end=' ')
        else:
            print('-',end=' ')
    print()

for i in range(n):
    for j in range(n):
        print(f"({i},{j})",end='')
    print()