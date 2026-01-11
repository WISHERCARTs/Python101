import pandas as pd

# อ่านข้อมูลจากไฟล์ CSV
data = pd.read_csv('./data.csv')

# กำหนดรายการท่าเรือที่ต้องการตรวจสอบ
embarked_ports = ['S', 'C', 'Q', 'UNK']

for port in embarked_ports:
    # กรองข้อมูลตามท่าเรือ และเรียงลำดับตาม 'Pclass' และ 'Fare'
    x = data[data['Embarked'] == port].sort_values(by=['Pclass', 'Fare'], ascending=[True, False])
    
    # เลือกเฉพาะคอลัมน์ที่ต้องการ
    x = x[['Pclass', 'Fare', 'Embarked']]
    
    # แสดงชื่อท่าเรือ
    print(f"Embarked: {port}")
    
    # แสดงข้อมูลผู้โดยสาร 5 คนแรกและ 5 คนสุดท้าย
    print(x.head(5))
    print(x.tail(5))
    print("\n" + "="*30 + "\n")  # เส้นคั่นสำหรับแยกแต่ละท่าเรือ
