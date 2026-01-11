num = int(input())

storage = {}

for i in range(num):

    x = int(input())
    y = int(input())
    name = input()
    
    if (x,y) not in storage:
        storage[(x,y)] = set()
    storage[(x,y)].add(name)
    
#print(storage)

count_item = {}

for k,v in storage.items():
    count_item[k] = len(set(v))
    # count_item[(x,y)] = len(set(v))
    
print(count_item)