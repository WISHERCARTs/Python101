class TreeNode:
    def __init__(self, data):
        self.data = data          # ข้อมูลของโหนด
        self.children = []        # รายการลูกของโหนด (general tree)

# ฟังก์ชัน DFS แบบ recursive
def dfs(node, target):
    print(f"Visiting node: {node.data}")  # แสดงว่าเรากำลังดูโหนดไหน

    if node.data == target:
        print("Found target!")
        return True  # เจอข้อมูลที่ต้องการ

    for child in node.children:
        # สำรวจลูกแต่ละตัวแบบ depth-first
        if dfs(child, target):
            return True  # ถ้าลูกคนไหนเจอแล้ว ให้หยุดการค้นหา

    return False  # ถ้าทั้งต้นไม้ไม่มี target

# สร้างตัวอย่าง Tree
root = TreeNode("A")
node_b = TreeNode("B")
node_c = TreeNode("C")
node_d = TreeNode("D")
node_e = TreeNode("E")
node_f = TreeNode("F")
node_g = TreeNode("G")

# โครงสร้างต้นไม้:
#        A
#      / | \
#     B  C  D
#        |
#        E
#       /
#      F
#     /
#    G

root.children = [node_b, node_c, node_d]
node_c.children = [node_e]
node_e.children = [node_f]
node_f.children = [node_g]

# ทดสอบ DFS
dfs(root, "G")  # ควรพิมพ์ว่า Found target!
