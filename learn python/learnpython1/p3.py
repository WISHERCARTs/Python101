# ได้เลย! ต่อไปนี้เป็น ข้อสอบที่ยากขึ้น พร้อมเฉลยสำหรับการสร้างและจัดการ DataFrame:

# ข้อสอบ: การสร้างและจัดการ DataFrame แบบซับซ้อน
# โจทย์:
# ให้เขียนโปรแกรมเพื่อตอบคำถามเกี่ยวกับคะแนนสอบของนักเรียนจากข้อมูลด้านล่าง:

# data = {
#     "Student": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
#     "Score": [85, 92, 88, 75, 60, 95],
#     "Grade": ["B", "A", "B+", "C", "D", "A+"],
#     "Passed": [True, True, True, False, False, True]
# }

# จาก DataFrame ที่สร้างขึ้นมา ให้เขียนโปรแกรมเพื่อ:

# แสดงเฉพาะข้อมูลของนักเรียนที่สอบผ่าน (Passed == True) และเรียงลำดับตามคะแนน (Score) จากมากไปน้อย
# เพิ่มคอลัมน์ 'Category' โดยกำหนดตามเกณฑ์ดังนี้:
# 'High' หากคะแนนมากกว่า 90
# 'Medium' หากคะแนนอยู่ระหว่าง 70 ถึง 90
# 'Low' หากคะแนนต่ำกว่า 70
# แสดงผล DataFrame ที่ผ่านการจัดการแล้ว

import pandas as pd

# ข้อมูล
data = {
    "Student": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
    "Score": [85, 92, 88, 75, 60, 95],
    "Grade": ["B", "A", "B+", "C", "D", "A+"],
    "Passed": [True, True, True, False, False, True]
}

# สร้าง DataFrame
df = pd.DataFrame(data)

# 1. แสดงเฉพาะข้อมูลของนักเรียนที่สอบผ่าน (Passed == True) และเรียงลำดับตามคะแนน (Score) จากมากไปน้อย
passed_students = df[df["Passed"] == True].sort_values(by="Score", ascending=False)
print("นักเรียนที่สอบผ่านเรียงตามคะแนน:")
print(passed_students)

# 2. เพิ่มคอลัมน์ 'Category' โดยกำหนดตามเกณฑ์
def categorize(score):
    if score > 90:
        return "High"
    elif 70 <= score <= 90:
        return "Medium"
    else:
        return "Low"

df["Category"] = df["Score"].apply(categorize)

# 3. แสดงผล DataFrame ที่ผ่านการจัดการแล้ว
print("\nDataFrame หลังจากเพิ่มคอลัมน์ 'Category':")
print(df)
