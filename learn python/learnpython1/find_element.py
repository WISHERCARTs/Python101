# ตัวอย่างการจำลองโครงสร้าง Tree และการทำงานของ find_element ด้วย DFS (preorder)

class TreeNode:
    def __init__(self, element):
        self._element = element
        self._children = []

    def add_child(self, child):
        self._children.append(child)

    def element(self):
        return self._element

    def children(self):
        return self._children


class SimpleTree:
    def __init__(self, root=None):
        self._root = root

    def root(self):
        return self._root

    def positions(self):
        """DFS preorder traversal generator"""
        def _subtree_preorder(node):
            yield node
            for child in node.children():
                yield from _subtree_preorder(child)

        if self._root is not None:
            yield from _subtree_preorder(self._root)

    def find_element(self, e):
        for p in self.positions():  # DFS traversal
            if p.element() == e:
                return p
        return None


# สร้างต้นไม้ตัวอย่าง
"""
        A
       / \
      B   C
     /
    D
"""

A = TreeNode("A")
B = TreeNode("B")
C = TreeNode("C")
D = TreeNode("D")

A.add_child(B)
A.add_child(C)
B.add_child(D)

tree = SimpleTree(A)

# ทดสอบ find_element
result = tree.find_element("D")
output = result.element() if result else "Not found"
output
