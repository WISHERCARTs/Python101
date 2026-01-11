'''จำนวนชั่วโมงที่ต้องชาร์จ รถไฟฟ้าให้เต็ม 
ค่าไฟที่ใช้ในการชาร์จ จนเต็ม 100% '''
capacity = float(input())
charge_rate = float(input())

#จำนวนชั่วโมงที่ต้องชาร์จ
hr_cr = capacity / charge_rate
#ค่าไฟในการชาร์จรถยนต์ไฟฟ้า -->ความจุสูงสุด*ค่าไฟต่อหน่วย
cost_cr = capacity * 4.5

#x,y ประกาศตัวแปรเพื่อให้ มีทศนิยมเป็นตามที่เรากำหนดเอง
x = round(hr_cr,2)
y = round(cost_cr,2)

print (f"{x}")
print (f"{y}")