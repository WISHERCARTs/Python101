def frequency(num_list, search):
    count = 0
    # วน loop เพื่อหาค่าที่ตรงกับ search
    for num in num_list:
        if num == search:
            count += 1
    return count

n = int(input())
num_list = []

for i in range(n):
    num = int(input())
    num_list.append(num)

# รับค่าตัวเลขที่ต้องการค้นหา
search = int(input())

# เรียกใช้ฟังก์ชัน frequency
result = frequency(num_list , search)

print(result)