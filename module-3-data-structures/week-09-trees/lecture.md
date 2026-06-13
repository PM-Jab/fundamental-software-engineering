# Week 9 — Trees

## From Linear to Hierarchical

So far, all our structures are linear — one thing after another. Trees are different. A tree is a **hierarchical** structure where data branches out from a root.

Trees are everywhere:
- File systems: folders contain folders contain files
- HTML DOM: elements contain elements
- Organizational charts: CEO → VP → Manager → Engineer
- Decision trees in machine learning
- Binary search trees in databases and maps

---

## Tree Terminology

```
            [10]          ← root (the top node)
           /    \
         [5]    [15]      ← children of 10
        /   \      \
      [3]   [7]   [20]   ← leaves (nodes with no children)
```

- **Root**: The top node (no parent)
- **Parent/Child**: Direct connection (10 is parent of 5 and 15)
- **Leaf**: A node with no children (3, 7, 20)
- **Depth**: Distance from root (root is depth 0, 5 is depth 1, 3 is depth 2)
- **Height**: Distance from a node to its deepest descendant (root height = 2 here)
- **Subtree**: Any node plus all its descendants

---

## Binary Trees

A **binary tree** is a tree where each node has at most 2 children (left and right).

```python
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
```

**Types:**
- **Full binary tree**: Every node has 0 or 2 children
- **Complete binary tree**: All levels are filled except possibly the last, filled left to right
- **Perfect binary tree**: All internal nodes have 2 children, all leaves at same depth

---

## Binary Search Tree (BST)

A BST is a binary tree with one powerful rule:

> For every node: all values in the **left subtree** are **smaller**, all values in the **right subtree** are **larger**.

```
        [10]
       /    \
     [5]    [15]
    /   \      \
  [3]   [7]   [20]
```

This ordering means you can search in O(log n) time by always going left (smaller) or right (larger).

**BST Search:**
```python
def search(root, target):
    if root is None:
        return False
    if root.value == target:
        return True
    if target < root.value:
        return search(root.left, target)   # go left
    else:
        return search(root.right, target)  # go right
```

**BST Insert:**
```python
def insert(root, value):
    if root is None:
        return TreeNode(value)   # found the spot
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root
```

---

## Tree Traversals

A traversal visits every node exactly once. There are four main ways:

### In-Order (Left → Root → Right)
```
3 → 5 → 7 → 10 → 15 → 20
```
For a BST, in-order traversal gives values in **sorted order**. 

```python
def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.value)
    inorder(root.right)
```

### Pre-Order (Root → Left → Right)
```
10 → 5 → 3 → 7 → 15 → 20
```
Used for copying a tree or serializing it.

### Post-Order (Left → Right → Root)
```
3 → 7 → 5 → 20 → 15 → 10
```
Used for deleting a tree (delete children before parent) or evaluating expression trees.

### Level-Order (BFS — Level by Level)
```
10 → 5 → 15 → 3 → 7 → 20
```
Uses a queue. Visit all nodes at depth 0, then depth 1, then depth 2, etc.

```python
from collections import deque

def level_order(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:  queue.append(node.left)
        if node.right: queue.append(node.right)
    return result
```

---

## BST vs. Balanced BST

A BST degrades if values are inserted in sorted order:

```
Insert 1, 2, 3, 4, 5 into a BST:
1
 \
  2
   \
    3
     \
      4
```

This is basically a linked list — O(n) search. To guarantee O(log n), use a **self-balancing BST** (AVL tree, Red-Black tree). Python's `sortedcontainers.SortedList` and Java's `TreeMap` use these internally.

For now, we'll work with basic BSTs and understand the concept. Balanced trees are a Data Structures 2 topic.

---

## This Week's Practice Problems

1. Maximum depth of a binary tree
2. Check if a binary tree is symmetric (mirror of itself)
3. Validate that a binary tree is a valid BST
4. Find the lowest common ancestor of two nodes
5. Serialize and deserialize a binary tree (convert to/from a string)
