def delete(root, key):
    if root is None:
        return None

    # 🧭 เดินหา key ที่จะลบ
    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    else:
        # 🎯 เจอโหนดที่ต้องการลบ
        # 👉 Case 1: ไม่มีลูก
        if root.left is None and root.right is None:
            return None
        # 👉 Case 2: มีลูกข้างเดียว
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left 
        else:
            # ✅ Case 3: มีลูก 2 คน
            # → หา "ค่าที่เล็กที่สุดใน subtree ขวา"
            min_larger_node = find_min(root.right)
            root.key = min_larger_node.key  # แทนที่ค่า
            # 🔁 ลบโหนดที่ถูกย้ายขึ้นมา
            root.right = delete(root.right, min_larger_node.key)

    return root

# 🔍 หา node ที่มีค่าน้อยที่สุด (ใช้ในกรณีแทนที่)
def find_min(node):
    current = node
    while current.left is not None:
        current = current.left
    return current
