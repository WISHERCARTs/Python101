def _validate(self, p):
    if not isinstance(p, self.Position):
        raise TypeError('p must be proper Position type')
    if p._container is not self:
        raise ValueError('p does not belong to this container')
    if p._node._parent is p._node:
        raise ValueError('p is no longer valid')
    return p._node


# T = LinkedBinaryTree()
# p = T.add_root("A")
# print(T._validate(p))  # ✅ ควร return node ของ A
