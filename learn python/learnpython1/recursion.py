def recursion(x):
    if x == 0:
        print(x)  # กรณีฐาน (Base Case) พิมพ์ค่า 0
    else:
        recursion(x - 1)  # เรียกซ้ำ ลดค่าลงทีละ 1
        print(x)  # พิมพ์ค่าตอนย้อนกลับ


def recursion2(x):
    if x == 0:
        print(x)  # กรณีฐาน (Base Case) พิมพ์ค่า 0
    else:
        print(x)  # พิมพ์ค่า
        recursion2(x - 1)  # เรียกซ้ำ ลดค่าลงทีละ 1
        

recursion(3)
recursion2(3)