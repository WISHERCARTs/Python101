x = int(input())
y = int(input())
d = int(input())
c = 0

for i in range(x,y+1):
    if i % d == 0:
        print(i, end=' ')
        c += 1
print('count='+ str(c))


'''x = int(input())
y = int(input())
d = int(input())
c = 0

for i in range (x,y+1):
    if  i % d == 0 :
        c += 1
        print(i, end=' ')

print('count='+ str(c))'''