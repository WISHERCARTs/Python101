import pandas as pd

# สร้างข้อมูล DataFrame
data = {
    "Student": ["Alice", "Bob", "Charlie", "David"],
    "Score": [85, 92, 88, 75],
    "Grade": ["B", "A", "B+", "C"]
}

# สร้าง DataFrame จากข้อมูล
df = pd.DataFrame(data)

# เพิ่มคอลัมน์ใหม่ชื่อ 'Pass'
df['Pass'] = df['Score'] > 80  # จะได้ True หากคะแนนมากกว่า 80, False หากน้อยกว่าหรือเท่ากับ 80

# แสดงข้อมูลทั้งหมดใน DataFrame
print(df)