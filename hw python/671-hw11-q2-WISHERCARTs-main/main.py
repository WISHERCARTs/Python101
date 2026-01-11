def list_manipulation(lst, command, location, value=None):
    if command == 'remove':
        if location == 'end':
            lst.pop()
        if location == 'beginning':
            lst.pop(0)
    elif command == 'add':
        if location == 'end':
            lst.append(value)
        if location == 'beginning':
            lst.insert(0,value)
    return lst

A = []
print()
for i in range(3):
    A.append(input())

command = input()
location = input()
value = None

if command == 'add':
    value = input()

result = list_manipulation(A, command, location, value)

print(result)
'''
Example of Function Uses:
list_manipulation([1,2,3], "remove", "end", 1) # [1,2]
list_manipulation([1,2,3], "remove", "beginning",1) #  [2,3]
list_manipulation([1,2,3], "add", "beginning", 20) #  [20,1,2,3]
list_manipulation([1,2,3], "add", "end", 30) #  [1,2,3,30]
'''
