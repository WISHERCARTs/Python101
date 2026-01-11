class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self, child):
        child.parent = self # ตั้ง parent ของ child ให้เป็นโหนดปัจจุบัน
        self.children.append(child) # เพิ่ม child ลงใน list children
    
    def print_tree(self, level = 0):
        print(" " * level * 4 + str(self.data)) # จัดระดับตาม level (indentation)
        for child in self.children:
            child.print_tree(level + 1)  # เรียก print_tree ซ้ำสำหรับลูก

    @staticmethod
    def build_family_tree():
        abraham = TreeNode("Abreham")
        isaac = TreeNode("Isaac")
        ishmael = TreeNode("Ishmael")
        abraham.add_child(isaac) # Isaac เป็นลูกของ Abraham
        abraham.add_child(ishmael)

        jacob = TreeNode("Jacob (Israel)")
        esau = TreeNode("Esau")
        isaac.add_child(jacob)
        isaac.add_child(esau)

        return abraham
    
root = TreeNode.build_family_tree() # สร้างต้นไม้
root.print_tree() # พิมพ์โครงสร้าง

# 📌 สรุปหลักการทำงาน
# TreeNode เป็นโหนดในต้นไม้ ที่เก็บข้อมูล data, children และ parent
# ใช้ add_child() เพื่อเชื่อมโยงโหนดลูกกับพ่อ
# ใช้ print_tree() พิมพ์โครงสร้างต้นไม้แบบมีลำดับชั้น
# ใช้ @staticmethod build_family_tree() เพื่อสร้างต้นไม้แบบเป็นระบบ
# เรียก print_tree() เพื่อดูโครงสร้างต้นไม้ที่สร้างขึ้น