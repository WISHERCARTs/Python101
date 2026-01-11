class BinarySearchTree:
    """A binary search tree (BST) implementation."""
    
    class Node:
        """Represents a node in the binary tree."""
        def __init__(self, element, parent=None, left=None, right=None):
            # กำหนดค่าต่าง ๆ ของโหนด
            self.element = element  # ค่าในโหนด (ข้อมูลที่เก็บ)
            self.parent = parent    # อ้างอิงไปยังพ่อของโหนดนี้
            self.left = left        # อ้างอิงไปยังลูกซ้ายของโหนดนี้
            self.right = right      # อ้างอิงไปยังลูกขวาของโหนดนี้

    def __init__(self):
        """Initialize an empty BST."""
        self.root = None  # ต้นไม้เริ่มต้นจะไม่มีโหนด (root)
        self.size = 0      # ขนาดของต้นไม้เริ่มต้นเป็น 0

    def add_root(self, element):
        """Adds a root to an empty tree."""
        if self.root is not None:
            raise ValueError("Root already exists")  # ถ้ามี root อยู่แล้วจะไม่สามารถเพิ่มใหม่ได้
        self.root = self.Node(element)  # สร้างโหนดใหม่และกำหนดให้เป็น root
        self.size = 1  # ขนาดของต้นไม้เพิ่มขึ้น
        return self.root  # คืนค่าพิกัดของ root

    def find_min(self, node):
        """Finds the minimum node in the given subtree."""
        # ค้นหาโหนดที่มีค่าน้อยที่สุดใน subtree นี้
        while node.left:  # ถ้ามีลูกซ้าย (ค่าน้อยที่สุดจะอยู่ทางซ้าย)
            node = node.left  # ไปที่ลูกซ้าย
        return node  # คืนค่าโหนดที่ค่าน้อยที่สุด

    def insert(self, element):
        """Inserts a new element into the BST."""
        if self.root is None:
            self.root = self.Node(element)  # ถ้าต้นไม้ว่างให้เพิ่ม root
            self.size = 1  # ขนาดของต้นไม้เป็น 1
            return self.root  # คืนค่าพิกัดของ root
        
        node = self.root  # เริ่มค้นหาจาก root
        while node:
            if element < node.element:
                # ถ้าค่าที่จะเพิ่มน้อยกว่าค่าในโหนดปัจจุบัน
                if node.left:
                    node = node.left  # ไปที่ลูกซ้าย
                else:
                    node.left = self.Node(element, parent=node)  # ถ้าไม่มีลูกซ้าย สร้างลูกซ้ายใหม่
                    self.size += 1  # ขนาดต้นไม้เพิ่มขึ้น
                    return node.left  # คืนค่าพิกัดของลูกซ้าย
            else:
                # ถ้าค่าที่จะเพิ่มมากกว่าค่าในโหนดปัจจุบัน
                if node.right:
                    node = node.right  # ไปที่ลูกขวา
                else:
                    node.right = self.Node(element, parent=node)  # ถ้าไม่มีลูกขวา สร้างลูกขวาใหม่
                    self.size += 1  # ขนาดต้นไม้เพิ่มขึ้น
                    return node.right  # คืนค่าพิกัดของลูกขวา

    def search(self, element):
        """Searches for an element in the BST."""
        node = self.root  # เริ่มต้นจาก root
        while node:
            if element == node.element:
                return node  # เจอแล้วคืนค่าพิกัดของโหนด
            elif element < node.element:
                node = node.left  # ถ้าค่าที่จะค้นหาน้อยกว่าไปทางซ้าย
            else:
                node = node.right  # ถ้าค่าที่จะค้นหามากกว่าไปทางขวา
        return None  # ถ้าไม่เจอ คืนค่า None

    def delete(self, element):
        """Deletes a node from the BST."""
        node = self.search(element)  # ค้นหาโหนดที่ต้องการลบ
        if node is None:
            return None  # ถ้าไม่พบโหนดที่จะลบ คืนค่า None

        if node.left and node.right:
            # ถ้ามีลูกสองข้าง
            successor = self.find_min(node.right)  # หา Inorder Successor (โหนดที่เล็กที่สุดในขวา)
            node.element = successor.element  # เปลี่ยนค่าของโหนดนี้เป็นค่าของ successor
            node = successor  # เลื่อนไปที่ successor เพื่อทำการลบ

        # ตอนนี้โหนดที่จะลบจะเหลือแค่ลูกข้างเดียวหรือลูกไม่มี
        child = node.left if node.left else node.right  # เลือกลูกที่เหลือ (ถ้ามี)
        if node is self.root:
            self.root = child  # ถ้าเป็น root ต้องอัพเดต root ใหม่
            if child:
                child.parent = None  # ถ้ามีลูกต้องเปลี่ยน parent ของลูกเป็น None
        else:
            parent = node.parent
            if node is parent.left:
                parent.left = child  # ถ้าเป็นลูกซ้ายของ parent อัพเดตลูกซ้าย
            else:
                parent.right = child  # ถ้าเป็นลูกขวาของ parent อัพเดตลูกขวา
            if child:
                child.parent = parent  # ถ้ามีลูกต้องเปลี่ยน parent ของลูกเป็น parent

        self.size -= 1  # ขนาดต้นไม้ลดลง
        return node.element  # คืนค่า element ที่ลบออกไป

    def inorder_traversal(self, node):
        """Performs inorder traversal and prints elements."""
        if node:
            self.inorder_traversal(node.left)  # ไปที่ลูกซ้ายก่อน
            print(node.element, end=" ")  # พิมพ์ค่าในโหนดปัจจุบัน
            self.inorder_traversal(node.right)  # ไปที่ลูกขวาหลังจากพิมพ์

# ✅ ทดสอบการทำงานของ BST
bst = BinarySearchTree()  # สร้างต้นไม้ใหม่
bst.insert(50)  # เพิ่มค่า 50
bst.insert(30)  # เพิ่มค่า 30
bst.insert(70)  # เพิ่มค่า 70
bst.insert(20)  # เพิ่มค่า 20
bst.insert(40)  # เพิ่มค่า 40
bst.insert(60)  # เพิ่มค่า 60
bst.insert(80)  # เพิ่มค่า 80

print("Inorder Traversal (Sorted Order):")
bst.inorder_traversal(bst.root)  # คำสั่งท่องต้นไม้แบบ inorder (จะพิมพ์ตามลำดับ 20 30 40 50 60 70 80)

print("\nDeleting 50 (Root Node)")
bst.delete(50)  # ลบโหนดที่มีค่า 50 (root node)
print("Inorder Traversal after Deletion:")
bst.inorder_traversal(bst.root)  # คำสั่งท่องต้นไม้หลังจากลบ (จะพิมพ์ 20 30 40 60 70 80)


