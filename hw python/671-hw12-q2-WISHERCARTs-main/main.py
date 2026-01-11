#---- function combine_words ----#
def combine_words(word, **kwargs):
    position = kwargs.get('position', '')  # รับค่า position จาก kwargs
    extra = kwargs.get('extra', '')  # รับค่า extra จาก kwargs
    
    # ตรวจสอบว่า position เป็น prefix หรือ suffix
    if position == 'prefix':
        return extra + word  # ถ้าเป็น prefix ให้เติม extra ข้างหน้า word
    elif position == 'suffix':
        return word + extra  # ถ้าเป็น suffix ให้เติม extra ต่อท้าย word
    else:
        return word  # ถ้าไม่ใช่ prefix หรือ suffix ให้ return word ตามเดิม

#---- รับค่า input ----#
input_text = input()  # รับคำหลัก
position_text = input()  # รับตำแหน่ง (prefix หรือ suffix)
extra_text = input()  # รับคำที่จะเติม

#---- เรียกใช้งานฟังก์ชัน combine_words ----#
result = combine_words(input_text, position=position_text, extra=extra_text)

#---- แสดงผลลัพธ์ ----#
print(result)
