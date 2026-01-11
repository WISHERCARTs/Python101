import pandas as pd

# รับคำที่ต้องการนับจากผู้ใช้
word = input()

# อ่านข้อมูลจากไฟล์ CSV
data = pd.read_csv('./data.csv')

# นับจำนวนครั้งที่คำปรากฏในคอลัมน์ 'text' และรวมผลลัพธ์ทั้งหมด
data = data['text'].str.count(word).sum()

# แสดงผลลัพธ์
print(data)
