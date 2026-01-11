n = int(input())
shoping_list = []
item = dict()

for i in range(n):
    name_1 = input()
    quantity_1 = int(input())
    price_1 = float(input())
    item = dict(name = name_1,quantity = quantity_1 ,price = price_1)
    shoping_list.append(item)

print(shoping_list)
total = 0 
for key in  shoping_list:
    total += key['quantity']*key['price']
print(total)