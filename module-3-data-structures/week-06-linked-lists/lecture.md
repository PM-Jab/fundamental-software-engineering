# Week 6 — Linked Lists

## Why Not Just Use Arrays?

Arrays are great, but they have a critical weakness: **insertion and deletion in the middle require shifting all subsequent elements — O(n)**. If you're constantly inserting and removing from the front or middle of a large list, arrays are slow.

Linked lists solve this. They sacrifice random access to gain fast insertion and deletion anywhere.

---

## What is a Linked List?

A linked list is a sequence of **nodes**. Each node contains:
1. A **value** (the data)
2. A **pointer** (a reference) to the next node

```
[10 | *] → [20 | *] → [30 | *] → None
  head
```

The last node points to `None` (or `null`) to signal the end.

There is **no contiguous memory**. Nodes can be scattered anywhere in RAM. The only way to reach node 3 is to follow the chain: head → node 1 → node 2 → node 3.

---

## Singly vs. Doubly Linked List

**Singly linked list:** Each node has one pointer — to the next node.
```
[10 | next→] → [20 | next→] → [30 | None]
```

**Doubly linked list:** Each node has two pointers — next and previous.
```
None ← [10 | prev← | next→] ↔ [20 | prev← | next→] ↔ [30 | prev← | None]
```

The doubly linked list allows traversal in both directions, which makes some operations easier (like deleting a node when you already have a pointer to it).

---

## Big-O Comparison

| Operation | Array | Linked List |
|-----------|-------|-------------|
| Access by index | O(1) ✓ | O(n) ✗ |
| Search | O(n) | O(n) |
| Insert at head | O(n) | O(1) ✓ |
| Insert at tail | O(1) amortized | O(1) if tail pointer ✓ |
| Insert at middle | O(n) | O(n) (traversal) + O(1) (actual insert) |
| Delete at head | O(n) | O(1) ✓ |
| Delete at middle | O(n) | O(n) (traversal) + O(1) (actual delete) |
| Memory | Compact | Extra memory for pointers |

**Bottom line:** Use a linked list when you frequently insert/delete at the head or when you're building structures like stacks and queues.

---

## The Node and List in Python

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None   # pointer to the next node

class LinkedList:
    def __init__(self):
        self.head = None   # pointer to the first node
        self.size = 0
```

---

## Core Operations Visualized

### Append (insert at tail)
```
Before: [10] → [20] → None
Add 30:
  1. Create new node: [30 | None]
  2. Find the last node (traverse to where .next is None)
  3. Set last.next = new_node
After:  [10] → [20] → [30] → None
```

### Prepend (insert at head) — O(1)
```
Before: [10] → [20] → None
Add 5 at head:
  1. Create new node: [5 | None]
  2. Set new_node.next = self.head
  3. Set self.head = new_node
After:  [5] → [10] → [20] → None
```

### Delete a node
```
Before: [5] → [10] → [20] → [30] → None
Delete 20:
  1. Traverse until current.next.value == 20
  2. Set current.next = current.next.next
  (This "skips over" the node, making it unreachable)
After:  [5] → [10] → [30] → None
```

---

## Common Techniques

### The Slow/Fast Pointer (Floyd's Algorithm)

Use two pointers moving at different speeds to find the middle or detect cycles.

```python
def find_middle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next        # moves 1 step
        fast = fast.next.next   # moves 2 steps
    return slow   # when fast reaches end, slow is at middle
```

### Reversing a Linked List

```python
def reverse(head):
    prev = None
    current = head
    while current:
        next_node = current.next   # save next
        current.next = prev        # reverse the pointer
        prev = current             # advance prev
        current = next_node        # advance current
    return prev   # prev is now the new head
```

---

## This Week's Practice Problems

1. Reverse a linked list (iteratively, then recursively)
2. Find the middle of a linked list in one pass
3. Detect if a linked list has a cycle
4. Remove the nth node from the end (one pass — hint: use two pointers offset by n)
5. Merge two sorted linked lists into one sorted list
