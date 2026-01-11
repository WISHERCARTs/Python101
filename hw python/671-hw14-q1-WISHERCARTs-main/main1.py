import pandas as pd

# นำเข้าข้อมูลจากไฟล์
df = pd.read_csv('data.csv')

# 1. จำนวนผู้โดยสารทั้งหมด
total_passengers = df.shape[0]
print(f"จำนวนผู้โดยสารทั้งหมด: {total_passengers}")

# 2. รายชื่อผู้โดยสารที่รอดชีวิต
survived_passengers = df[df['Survived'] == 1]
print("รายชื่อผู้โดยสารที่รอดชีวิต:\n", survived_passengers[['Name', 'Survived']])

# 3. ค่าเฉลี่ยอายุของผู้โดยสารที่รอดชีวิตและไม่รอดชีวิต
average_age_survived = df[df['Survived'] == 1]['Age'].mean()
average_age_not_survived = df[df['Survived'] == 0]['Age'].mean()
print(f"ค่าเฉลี่ยอายุของผู้รอดชีวิต: {average_age_survived}")
print(f"ค่าเฉลี่ยอายุของผู้ไม่รอดชีวิต: {average_age_not_survived}")

# 4. จำนวนผู้โดยสารในแต่ละชั้นโดยสาร
pclass_counts = df['Pclass'].value_counts()
print("จำนวนผู้โดยสารในแต่ละชั้น:\n", pclass_counts)

# 5. ค่าโดยสารเฉลี่ยตามท่าขึ้นเรือ
average_fare_by_embarked = df.groupby('Embarked')['Fare'].mean()
print("ค่าโดยสารเฉลี่ยในแต่ละท่า:\n", average_fare_by_embarked)
