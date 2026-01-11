from Tree_ADT import Tree

class LinkedTree(Tree):
    """Linked representation of a general tree structure."""

    class Node:
        """Node structure for a linked tree."""
        __slots__ = '_element', '_parent', '_children'

        def __init__(self, element, parent=None):
            self._element = element
            self._parent = parent
            self._children = []  # List to store children nodes

    class Position(Tree.Position):
        """Abstraction representing the location of a single element in the tree."""
        def __init__(self, container, node):
            self._container = container
            self._node = node

        def element(self):
            return self._node._element

        def __eq__(self, other):
            return isinstance(other, LinkedTree.Position) and other._node is self._node

    def _validate(self, p):
        """Return the node associated with position p, or raise an error if invalid."""
        if not isinstance(p, self.Position):
            raise TypeError("p must be a valid Position type")
        if p._container is not self:
            raise ValueError("p does not belong to this tree")
        if p._node._parent is p._node:  # Convention for deprecated nodes
            raise ValueError("p is no longer valid")
        return p._node

    def _make_position(self, node):
        """Return Position instance for given node (or None if no node)."""
        return self.Position(self, node) if node is not None else None

    def __init__(self):
        """Create an initially empty tree."""
        self._root = None
        self._size = 0

    def root(self):
        """Return the root position of the tree (or None if empty)."""
        return self._make_position(self._root)

    def parent(self, p):
        """Return the parent position of p (or None if p is root)."""
        node = self._validate(p)
        return self._make_position(node._parent)

    def num_children(self, p):
        """Return the number of children of position p."""
        node = self._validate(p)
        return len(node._children)

    def children(self, p):
        """Generate an iteration of Positions representing p's children."""
        node = self._validate(p)
        for child in node._children:
            yield self._make_position(child)

    def __len__(self):
        """Return the total number of elements in the tree."""
        return self._size

    def add_root(self, e):
        """Add a root node with element e, returning its Position."""
        if self._root is not None:
            raise ValueError("Root already exists")
        self._root = self.Node(e)
        self._size = 1
        return self._make_position(self._root)

    def add_child(self, p, e):
        """Add a new child with element e to position p, returning its Position."""
        node = self._validate(p)
        new_node = self.Node(e, parent=node)
        node._children.append(new_node)
        self._size += 1
        return self._make_position(new_node)

    def is_leaf(self, p):
        """Return True if position p is a leaf (has no children)."""
        return self.num_children(p) == 0

    def is_root(self, p):
        """Return True if position p is the root of the tree."""
        return self.root() == p

    def is_empty(self):
        """Return True if the tree is empty."""
        return self._size == 0

    def remove(self, p):
        """Remove node at position p and all its subtree."""
        node = self._validate(p)
        if node._parent is None:
            self._root = None  # Removing the root
        else:
            parent = node._parent
            parent._children.remove(node)

        node._parent = node  # Mark node as deprecated
        self._size -= 1

    def depth(self, p):
        """Return the depth of node p in the tree."""
        if self.is_root(p):
            return 0
        else:
            return 1 + self.depth(self.parent(p))

    def _height2(self, p):
        """Return the height of subtree rooted at Position p."""
        if self.is_leaf(p):
            return 0
        else:
            return 1 + max((self._height2(c) for c in self.children(p)), default=0)

    def height(self, p=None):
        """Return the height of the entire tree or subtree rooted at Position p."""
        if p is None:
            p = self.root()
        return self._height2(p)
