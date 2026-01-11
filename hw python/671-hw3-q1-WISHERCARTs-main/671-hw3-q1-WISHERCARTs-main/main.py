a = float(input())
b = float(input())
c = float(input())

# เราตรวจสอบด้านทั้งหมดมีค่ามากกว่า 0 ไหม
if a <= 0 or b <= 0 or c <= 0:
    print("Invalid triangle")
elif a+c<b :
        print("Invalid triangle")
# ผลบวกของสองด้านใด ๆ มีค่ามากกว่าด้านที่สามหรือไม่
elif a + b > c and a + c > b and b + c > a:
    print("Valid triangle")
    if a == b == c :
         print("Equilateral")
    elif a == b or a==c or c==b :
         print("Isosceles")
    elif a!=b and a!=c or b!=a and b!=c or c!=a and c!=b:
         print("Scalene")
else :
    print("Invalid triangle")