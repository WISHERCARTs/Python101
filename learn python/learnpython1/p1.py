
# ได้เลย! นี่คือโจทย์ที่น่าสนใจเกี่ยวกับ Pandas และ NumPy พร้อมแนวทางการทำงาน:

# โจทย์ 1 (Pandas): การวิเคราะห์ข้อมูล
# อ่านไฟล์ CSV ชื่อ sales_data.csv ที่มีข้อมูลดังนี้:
# Date: วันที่
# Product: ชื่อสินค้า
# Price: ราคาสินค้า
# Quantity: จำนวนที่ขายได้
# เพิ่มคอลัมน์ใหม่ชื่อ Total ซึ่งคำนวณจาก Price * Quantity
# ค้นหา:
# ยอดขายรวม (Total) ของสินค้าทั้งหมด
# สินค้าที่ขายได้มากที่สุด (เรียงจาก Quantity)

import pandas as pd

# อ่านไฟล์ CSV
file_path = 'sales_data.csv'  # เปลี่ยนชื่อไฟล์ให้ตรงกับของคุณ
df = pd.read_csv(file_path)

# แสดงข้อมูลใน DataFrame
print("Data in CSV file:")
print(df)

# เพิ่มคอลัมน์ใหม่ Total (คำนวณยอดรวมต่อรายการ)
df['Total'] = df['Price'] * df['Quantity']

# คำนวณยอดขายรวม
total_sales = df['Total'].sum()
print(f"\nยอดขายรวม: {total_sales}")

# หาสินค้าที่ขายได้มากที่สุด
most_sold_product = df.groupby('Product')['Quantity'].sum().idxmax()
most_sold_quantity = df.groupby('Product')['Quantity'].sum().max()
print(f"\nสินค้าที่ขายได้มากที่สุด: {most_sold_product} ({most_sold_quantity} units)")