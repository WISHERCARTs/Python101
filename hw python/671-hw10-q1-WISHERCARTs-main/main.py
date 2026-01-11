n = int(input())
nums = []
d = dict()

for i in range(n):
    x = int(input())
    nums.append(x)
    if nums[i] % 2 == 1 :
        d[nums[i]] = 'odd'
    if nums[i] % 2 == 0 :
        d[nums[i]] = 'even'
print(d)   