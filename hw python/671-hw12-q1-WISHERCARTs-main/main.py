# YOUR CODE HERE

#----   function   ----#
def sum_even_values(nums_list):
    total = 0 # สร้างตัวแปรเก็บผลรวม
    for num in nums_list: # วน loop ผ่านตัวเลขใน list
        if num %2 == 0: # ตรวจสอบว่าตัวเลขเป็นจำนวนคู่
            total += num # ถ้าเป็นจำนวนคู่ ให้บวกเข้ากับ total

    return total # return ผลรวมของจำนวนคู่

n = int(input()) 
nums_list = []

#----loop to get the data for the list----#
for i in range(n):
    a = int(input()) # รับตัวเลขทีละตัว
    nums_list.append(a) # เพิ่มตัวเลขลงใน list

#----print and call the function----#

print(sum_even_values(nums_list)) # เรียกฟังก์ชันเพื่อแสดงผลรวมของจำนวนคู่