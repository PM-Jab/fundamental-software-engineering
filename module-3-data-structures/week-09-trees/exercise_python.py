"""
Week 9 Exercise — Trees & Binary Search Trees
================================================
Build a BST from scratch, implement traversals, and solve tree problems.

Run with:  python exercise_python.py
"""

from collections import deque


# ===========================================================================
# TREE NODE
# ===========================================================================

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def __repr__(self):
        return f"TreeNode({self.value})"


# ===========================================================================
# TASK 1 — Build a Binary Search Tree
# ===========================================================================

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value: int) -> None:
        """Insert value into the BST. Duplicate values are ignored."""
        # TODO: Use the recursive helper below, or implement iteratively
        self.root = self._insert(self.root, value)

    def _insert(self, node: TreeNode, value: int) -> TreeNode:
        """Recursive insert. Returns the (possibly new) subtree root."""
        # TODO:
        # - If node is None: return TreeNode(value)
        # - If value < node.value: node.left = self._insert(node.left, value)
        # - If value > node.value: node.right = self._insert(node.right, value)
        # - Return node
        pass

    def search(self, value: int) -> bool:
        """Return True if value exists in the BST."""
        # TODO: Implement recursive or iterative search
        pass

    def inorder(self) -> list[int]:
        """Return all values in sorted order (in-order traversal)."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node: TreeNode, result: list) -> None:
        """TODO: Left → visit → Right"""
        pass

    def preorder(self) -> list[int]:
        """Return values in pre-order (Root → Left → Right)."""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node: TreeNode, result: list) -> None:
        """TODO: Visit → Left → Right"""
        pass

    def level_order(self) -> list[int]:
        """Return values in level-order (BFS, left to right per level)."""
        if not self.root:
            return []
        result = []
        queue = deque([self.root])
        # TODO: BFS using the queue
        # While queue not empty: dequeue node, add value, enqueue children
        pass

    def height(self) -> int:
        """Return the height of the tree (0 for a single node, -1 for empty)."""
        return self._height(self.root)

    def _height(self, node: TreeNode) -> int:
        """TODO: max(height(left), height(right)) + 1"""
        pass


# ===========================================================================
# TASK 2 — Maximum Depth
# ===========================================================================

def max_depth(root: TreeNode) -> int:
    """
    Return the maximum depth of a binary tree.
    Depth = number of nodes on the longest path from root to a leaf.

    Examples:
        [3, 9, 20, null, null, 15, 7]  →  3
        [1, null, 2]                    →  2
        []                              →  0
        [1]                             →  1
    """
    # TODO: Base case: if root is None, return 0
    # Recursive case: 1 + max(max_depth(root.left), max_depth(root.right))
    pass


# ===========================================================================
# TASK 3 — Validate BST
# ===========================================================================

def is_valid_bst(root: TreeNode) -> bool:
    """
    Determine if a binary tree is a valid Binary Search Tree.

    A BST is valid if:
    - left subtree contains only values LESS THAN root
    - right subtree contains only values GREATER THAN root
    - both subtrees are also valid BSTs

    Common mistake: only checking immediate children is not enough!
    Example of an invalid BST that tricks simple approaches:
         10
        /  \
       5    15
      / \
     3   12   ← 12 > 10 but is in the LEFT subtree of 10!

    Use min/max bounds passed down during recursion.
    """
    def validate(node, min_val, max_val):
        if node is None:
            return True
        # TODO:
        # If node.value <= min_val or node.value >= max_val: return False
        # Recurse: validate(node.left, min_val, node.value)
        #          validate(node.right, node.value, max_val)
        pass

    return validate(root, float('-inf'), float('inf'))


# ===========================================================================
# TASK 4 — Lowest Common Ancestor
# ===========================================================================

def lowest_common_ancestor(root: TreeNode, p: int, q: int) -> int:
    """
    Find the lowest common ancestor (LCA) of two values p and q in a BST.

    The LCA is the deepest node that has both p and q as descendants
    (a node can be a descendant of itself).

    Because this is a BST, you can use the BST property:
    - If both p and q are less than root.value: LCA is in the left subtree
    - If both p and q are greater than root.value: LCA is in the right subtree
    - Otherwise: root is the LCA (it's the split point)

    Args:
        root: Root of the BST
        p, q: The two values to find LCA for (both guaranteed to exist)

    Returns:
        The value of the LCA node
    """
    # TODO: Navigate using BST property
    pass


# ===========================================================================
# TASK 5 — Level Order Level by Level
# ===========================================================================

def level_order_levels(root: TreeNode) -> list[list[int]]:
    """
    Return the values of a binary tree grouped by level.

    Example:
        Tree:
              3
             / \
            9  20
              /  \
             15   7
        Output: [[3], [9, 20], [15, 7]]
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    # TODO: BFS, but track level boundaries
    # At the start of each iteration, the queue contains exactly one level's nodes
    # Hint: process len(queue) nodes per level
    pass


# ===========================================================================
# HELPERS — Build tree from list (level-order)
# ===========================================================================

def build_tree(values: list) -> TreeNode:
    """
    Build a binary tree from a list in level-order.
    None means no node at that position.

    Example: [3, 9, 20, None, None, 15, 7]
         3
        / \
       9  20
         /  \
        15   7
    """
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 9 Tests")
    print("=" * 50)

    # Task 1 — BST
    bst = BST()
    for v in [10, 5, 15, 3, 7, 20]:
        bst.insert(v)
    assert bst.search(7) == True
    assert bst.search(99) == False
    assert bst.inorder() == [3, 5, 7, 10, 15, 20]
    assert bst.preorder() == [10, 5, 3, 7, 15, 20]
    assert bst.level_order() == [10, 5, 15, 3, 7, 20]
    assert bst.height() == 2
    print("✓ Task 1: BST")

    # Task 2 — Max Depth
    root1 = build_tree([3, 9, 20, None, None, 15, 7])
    assert max_depth(root1) == 3
    root2 = build_tree([1, None, 2])
    assert max_depth(root2) == 2
    assert max_depth(None) == 0
    print("✓ Task 2: max_depth()")

    # Task 3 — Valid BST
    valid_root = build_tree([5, 3, 7, 2, 4, 6, 8])
    assert is_valid_bst(valid_root) == True
    invalid_root = build_tree([5, 1, 4, None, None, 3, 6])
    assert is_valid_bst(invalid_root) == False
    print("✓ Task 3: is_valid_bst()")

    # Task 4 — LCA
    bst2 = BST()
    for v in [6, 2, 8, 0, 4, 7, 9, 3, 5]:
        bst2.insert(v)
    assert lowest_common_ancestor(bst2.root, 2, 8) == 6
    assert lowest_common_ancestor(bst2.root, 2, 4) == 2
    assert lowest_common_ancestor(bst2.root, 3, 5) == 4
    print("✓ Task 4: lowest_common_ancestor()")

    # Task 5 — Level Order Levels
    root3 = build_tree([3, 9, 20, None, None, 15, 7])
    assert level_order_levels(root3) == [[3], [9, 20], [15, 7]]
    assert level_order_levels(None) == []
    print("✓ Task 5: level_order_levels()")

    print()
    print("All tests passed! 🎉")
    print()
    print("MODULE 3 COMPLETE — You've built Arrays, Linked Lists,")
    print("Stacks, Queues, Hash Tables, and Trees from scratch.")
    print("Commit everything and tag it: git tag v3-complete")


if __name__ == "__main__":
    run_tests()
