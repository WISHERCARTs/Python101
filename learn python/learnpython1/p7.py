# Exercise #1 (Dict, Tuple, Function)
# ให้สร้ำงโปรแกรมในกำรเก็บข้อมูลของ Staff โดยมีโครงสร้ำงดังนี้
# StaffList (List)
# Staff (Dictionary)
# name (string)
# salary (float)
# ot (int)
# Staff (Dictionary)
# name (string)
# salary (float)
# ot (int)  

staff_list = []
n = int(input())

for i in range(n):
    fname = input()
    lname = input()
    name = {fname,lname}
    salary = float(input())
    ot = int(input())

    staff ={
        "fname": fname,
        "lname": lname,
        "salary": salary,
        "ot" : ot
    }
    staff_list.append(staff)

def CalculatorOT():
    if ot <= 2:
        return ot*2
    elif ot <= 10:
        return (2*20)+((ot-2)*30)
    elif ot >10:
        return (2*20)+((10-2)*30)+((ot-10)*50)
    
# คำนวณค่า OT สำหรับพนักงานแต่ละคน
for staff in staff_list:
    staff['ot_payment'] = CalculatorOT(staff['ot'])

# หา Max OT และ Min OT
max_ot_staff = max(staff_list, key=lambda x: x['ot_payment'])
min_ot_staff = min(staff_list, key=lambda x: x['ot_payment'])

print(f"Max OT: ({max_ot_staff['fname']} {max_ot_staff['lname']}) : {max_ot_staff['ot_payment']:.2f}")
print(f"Min OT: ({min_ot_staff['fname']} {min_ot_staff['lname']}) : {min_ot_staff['ot_payment']:.2f}")