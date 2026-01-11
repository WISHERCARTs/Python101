le = []
vowels = ['a','e','i','o','u']
remove = []
while True:
    n = input()
    if n != '0':
        le.append(n)
    else:
        break
    
for i in le:
    for j in vowels:
        if i == j:
            remove.append(i)
for i in remove:
    le.remove(i)
print(le)