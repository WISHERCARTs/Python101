n = int(input())

while n <= 0 :
    n = n = int(input())
for i in range(1,n+1):
    output = ""
    if i % 3 == 0 and i % 5 == 0:
        output += "Fizz Buzz"
    elif i % 3 == 0:
        output += "Fizz"
    elif i % 5 == 0:
        output += "Buzz"
    elif output == "":
        output = str(i)
    print(output, end=" ")