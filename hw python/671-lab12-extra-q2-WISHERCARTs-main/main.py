# YOUR CODE HERE

#----   function   ----#
def number(nums_list):
    # ใช้ filter กับ lambda เพื่อกรองตัวเลขที่ไม่เป็นลบ
    return list(filter(lambda x: x >= 0, nums_list))

'''def number(nums_list):
    # กำหนดเงื่อนไขของ lambda function ที่จะใช้กรองตัวเลข
    def is_non_negative(x):
        return x >= 0  # จะ return True ถ้าค่า x >= 0

    # ใช้ filter เพื่อกรองเฉพาะตัวเลขที่ไม่เป็นลบ
    filtered_list = filter(is_non_negative, nums_list)

    # แปลงผลลัพธ์จาก filter เป็น list และ return
    return list(filtered_list) '''

n = int(input())
nums_list = []

#----loop to get the data for the list----#
for i in range(n):
    num = int(input())
    nums_list.append(num)

#----print and call the function----#
result = number(nums_list)
print(result)
