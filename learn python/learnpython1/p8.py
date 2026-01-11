# รับจำนวน n
n = int(input("Enter n: "))

# รับค่า lst1 และ lst2 จากผู้ใช้
lst1 = []
lst2 = []

print("Enter elements for lst1:")
for _ in range(n):
    lst1.append(int(input()))

print("Enter elements for lst2:")
for _ in range(n):
    lst2.append(int(input()))

# ฟังก์ชัน dummy_1
def dummy_1(lst1, lst2):
    """
    แทรกค่าของ lst2 เข้าไปใน lst1 ตามตำแหน่ง
    """
    result = []
    for i in range(len(lst1)):
        result.append(lst1[i])
        result.append(lst2[i])
    return result

# ฟังก์ชัน dummy_2
def dummy_2(lst):
    """
    กรองเฉพาะเลขคี่ใน list
    """
    return [x for x in lst if x % 2 != 0]

# เรียกใช้ฟังก์ชัน dummy_1 และ dummy_2
result1 = dummy_1(lst1, lst2)
result2 = dummy_2(result1)

# แสดงผลลัพธ์
print(result1)
print(result2)
