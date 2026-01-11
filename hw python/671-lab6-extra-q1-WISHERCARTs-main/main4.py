# รับจำนวนหน่วยที่ใช้ (kWh)
units = float(input("กรอกจำนวนหน่วยที่ใช้ (kWh): "))

# กำหนดค่าเริ่มต้นของค่าไฟ
total_cost = 0.0

# คำนวณค่าไฟตามอัตราขั้นบันได
if units <= 50:
    total_cost = units * 3.0
elif units <= 100:
    total_cost = (50 * 3.0) + ((units - 50) * 3.5)
else:
    total_cost = (50 * 3.0) + (50 * 3.5) + ((units - 100) * 4.0)

# แสดงผลค่าไฟฟ้า
print(f"ค่าไฟทั้งหมด: {total_cost} บาท")
