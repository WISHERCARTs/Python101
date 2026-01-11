m = int(input())

for i in range(m):
    space_count = m-i-1
    star_count  = 2*i+1
    print( '-' * space_count,end='')
    print( '*' * star_count,end='')
    print( '-' * space_count,end='')
    print()