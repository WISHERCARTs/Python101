''' 1. โจทย์เกี่ยวกับ Dictionary
โจทย์: เขียนโปรแกรมที่เก็บข้อมูลนักเรียนในรูปแบบ Dictionary ซึ่งแต่ละนักเรียนจะมีชื่อและคะแนนสอบ 3 วิชา (Math, Science, English) จากนั้นให้โปรแกรมคำนวณคะแนนเฉลี่ยของนักเรียนแต่ละคน

ข้อกำหนด:

เก็บข้อมูลนักเรียน 3 คน
ใช้ Dictionary ในการเก็บข้อมูลนักเรียน
แสดงผลคะแนนเฉลี่ยของนักเรียนแต่ละคน '''

dict = {}

for i in range(3):
    students = input()
    Math = int(input())
    Sci  = int(input())
    English = int(input())
    sum = float((Math+Sci+English)/3)
    students.append(dict)

print(dict)