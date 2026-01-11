def find_duplicated(text):
    # แบ่งข้อความ (text) ออกเป็นคำโดยใช้ space เป็นตัวแบ่งคำ
    words = text.split(' ')
    
    # สร้าง dictionary ที่ชื่อ word_count เพื่อเก็บจำนวนครั้งที่แต่ละคำปรากฏ
    word_count = dict()

    # ลูปผ่านคำทั้งหมดใน words
    for partofword in words:
        # ลบเครื่องหมายวรรคตอนที่ส่วนต้นและท้ายของคำ (.,!?) เพื่อให้เหลือแต่คำจริงๆ
        partofword = partofword.strip('.,!?')
        
        # ตรวจสอบว่าคำนี้มีอยู่ใน word_count แล้วหรือไม่
        if partofword in word_count:
            # ถ้ามีคำนี้ใน word_count แล้ว ให้เพิ่มจำนวนครั้งที่พบคำนี้ขึ้น 1
            word_count[partofword] += 1
        else:
            # ถ้ายังไม่มีคำนี้ใน word_count ให้ตั้งค่าเริ่มต้นเป็น 1
            word_count[partofword] = 1

    # สร้าง dictionary ที่ชื่อ duplicate เพื่อเก็บเฉพาะคำที่ปรากฏมากกว่า 1 ครั้ง
    duplicate = dict()
    
    # ลูปผ่านรายการคำและจำนวนครั้งที่พบใน word_count
    for w, c in word_count.items():
        # ถ้าจำนวนครั้งที่พบคำนี้มากกว่า 1 แสดงว่าเป็นคำซ้ำ
        if c > 1:
            # เพิ่มคำที่ซ้ำและจำนวนครั้งที่พบไปยัง dictionary duplicate
            duplicate[w] = c

    # ตรวจสอบว่ามีคำซ้ำหรือไม่
    if duplicate:
        # ถ้ามีคำซ้ำ ให้พิมพ์คำและจำนวนครั้งที่พบ
        for w, c in duplicate.items():
            print(f"{w}: {c}")
    else:
        # ถ้าไม่มีคำซ้ำ ให้พิมพ์ "no duplicated word"
        print("no duplicated word")

# เรียกใช้ฟังก์ชัน find_duplicated โดยให้รับข้อความจากการพิมพ์จากผู้ใช้
find_duplicated(input())