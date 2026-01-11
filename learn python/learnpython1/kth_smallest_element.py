# แนวคิดการแก้โจทย์
# ใช้ Inorder Traversal

# การท่อง BST แบบ Inorder Traversal (Left → Root → Right) จะให้ค่าที่เรียงลำดับจากน้อยไปมาก
# ดังนั้น ลำดับที่ K ที่เล็กที่สุด ก็คือค่าที่ได้จากการท่องต้นไม้ลำดับที่ K
# สองแนวทางในการแก้โจทย์

# วิธีที่ 1: ใช้ List เก็บค่า (O(N) Time, O(N) Space)
# ท่องไปตามต้นไม้แบบ inorder และเก็บค่าใน List
# ดึงค่าลำดับที่ K-1 ออกมา
# วิธีที่ 2: ใช้ตัวแปรนับแทน List (O(N) Time, O(1) Space)
# ใช้ตัวแปร count เพื่อนับจำนวนโหนดที่เราเดินทางถึง
# หยุดทันทีเมื่อเจอค่า K ที่ต้องการ

def kth_smallest_element(root, k):
    """Finds the Kth smallest element in a BST using inorder traversal."""
    element = []

    def inorder_traversal(node):
        """Helper function to perform inorder traversal."""
        if node is None or len(element) >= k:
            return
        