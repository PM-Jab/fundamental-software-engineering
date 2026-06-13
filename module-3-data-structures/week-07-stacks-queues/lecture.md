# Week 7 — Stacks & Queues

## Abstract Data Types

Before this week, we've focused on how data is stored in memory (arrays, linked lists). Now we shift to **Abstract Data Types (ADTs)** — structures defined by their *behavior*, not their implementation.

A stack can be built on top of an array or a linked list. What makes it a stack is the rules about how you access it.

---

## The Stack — LIFO

A **stack** follows **Last In, First Out**. The last item you put in is the first one you take out. Like a stack of plates — you add to the top, you take from the top.

```
Push 1:  [1]
Push 2:  [1, 2]
Push 3:  [1, 2, 3]
Pop:     returns 3  →  [1, 2]
Pop:     returns 2  →  [1]
Peek:    returns 1  →  [1]  (peek = look at top without removing)
```

**Stack operations:**
| Operation | Description | Time |
|-----------|-------------|------|
| `push(x)` | Add x to the top | O(1) |
| `pop()` | Remove and return the top element | O(1) |
| `peek()` / `top()` | Return top element without removing | O(1) |
| `is_empty()` | True if stack has no elements | O(1) |

**Real-world uses:**
- Your browser's back button (history of visited pages)
- Undo/redo in any editor
- Function call stack (how Python/Go manage function calls)
- Evaluating mathematical expressions
- Matching parentheses/brackets

**Python implementation:**
```python
# Python list makes a perfect stack
stack = []
stack.append(1)   # push
stack.append(2)
stack.pop()       # pop → returns 2
stack[-1]         # peek → 1
```

---

## The Queue — FIFO

A **queue** follows **First In, First Out**. The first item you put in is the first one you take out. Like a line at a coffee shop — first in line, first served.

```
Enqueue 1:  [1]
Enqueue 2:  [1, 2]
Enqueue 3:  [1, 2, 3]
Dequeue:    returns 1  →  [2, 3]
Dequeue:    returns 2  →  [3]
```

**Queue operations:**
| Operation | Description | Time |
|-----------|-------------|------|
| `enqueue(x)` | Add x to the back | O(1) |
| `dequeue()` | Remove and return the front element | O(1) |
| `peek()` / `front()` | Return front element without removing | O(1) |
| `is_empty()` | True if queue has no elements | O(1) |

**Real-world uses:**
- Print queues
- CPU scheduling
- Breadth-First Search (BFS) — you'll use this in trees/graphs
- Message queues (Kafka, RabbitMQ)
- Any "first come, first served" system

**Python implementation:**
```python
from collections import deque

queue = deque()
queue.append(1)      # enqueue to right
queue.append(2)
queue.popleft()      # dequeue from left → returns 1
```

**Why `deque` and not a list?**
`list.pop(0)` is O(n) — it has to shift all elements. `deque.popleft()` is O(1). Always use `deque` for queues.

---

## The Deque (Double-Ended Queue)

A **deque** (pronounced "deck") allows insertion and deletion at *both* ends.

```python
from collections import deque

d = deque()
d.append(1)        # add right
d.appendleft(0)    # add left
d.pop()            # remove right
d.popleft()        # remove left
```

---

## Monotonic Stack

A pattern you'll see in interview problems: maintain a stack where elements are always in sorted order (increasing or decreasing). When a new element would break the order, pop until it doesn't.

**Use case:** "Next Greater Element" — for each element, find the next element to its right that is larger.

```python
def next_greater(nums):
    result = [-1] * len(nums)
    stack = []   # stores indices

    for i, num in enumerate(nums):
        # While stack not empty and current > element at stack top:
        while stack and nums[stack[-1]] < num:
            idx = stack.pop()
            result[idx] = num
        stack.append(i)

    return result
# Input:  [2, 1, 2, 4, 3]
# Output: [4, 2, 4, -1, -1]
```

---

## Go Implementation Notes

Go doesn't have built-in stack or queue types. You build them from slices:

```go
// Stack
stack := []int{}
stack = append(stack, 1)          // push
top := stack[len(stack)-1]        // peek
stack = stack[:len(stack)-1]      // pop

// Queue (using a slice — simple but not O(1) dequeue for large inputs)
queue := []int{}
queue = append(queue, 1)          // enqueue
front := queue[0]                 // peek
queue = queue[1:]                 // dequeue (O(1) amortized, but allocates)
```

For production Go code, use a linked list or a ring buffer for large queues. For this course, slices are fine.

---

## This Week's Practice Problems

1. Implement a stack that also tracks the minimum element in O(1) time
2. Valid parentheses: given a string of brackets, determine if they're all properly matched
3. Implement a queue using only two stacks
4. Daily temperatures: given daily temperatures, find how many days until a warmer day
5. Sliding window maximum: find the max in every window of size k (use a deque)
