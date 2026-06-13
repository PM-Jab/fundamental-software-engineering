# Week 5 — Arrays & Strings

## The Most Fundamental Structure

An array is a collection of elements stored at **contiguous memory locations**. Every other data structure you'll learn this course is built on top of, or in contrast to, arrays.

Before we can understand why other structures exist, we need to deeply understand what arrays are good at — and where they fall short.

---

## How Arrays Work in Memory

Imagine computer memory as a row of numbered boxes. When you create an array of 5 integers:

```
Memory address:  1000  1004  1008  1012  1016
Value:            [42]  [17]  [ 8]  [93]  [55]
Index:              0     1     2     3     4
```

Because elements are packed together and each is the same size, finding element `i` is instant:
```
address(i) = base_address + (i × element_size)
```

**This is why array access is O(1) — constant time.** No matter how big the array, getting any element takes the same number of steps.

---

## Static vs. Dynamic Arrays

**Static array** — fixed size, set at creation time. Common in low-level languages (C, Go arrays).
```go
var scores [5]int   // exactly 5 ints, forever
```

**Dynamic array** — grows automatically as you add elements. Python's `list`, Go's `slice`, Java's `ArrayList`.

How does a dynamic array grow? It doesn't actually resize in place. When it runs out of room:
1. Allocate a new, larger block of memory (typically 2× the current size)
2. Copy all elements to the new block
3. Free the old block

This copy step is O(n) — but it happens rarely enough that appending to a dynamic array is **O(1) amortized** (fast on average).

---

## Big-O for Array Operations

| Operation | Time | Notes |
|-----------|------|-------|
| Access by index | O(1) | Instant — this is arrays' superpower |
| Search (unsorted) | O(n) | Must check every element |
| Search (sorted) | O(log n) | With binary search |
| Insert at end | O(1) amortized | Fast — unless resizing needed |
| Insert at middle/start | O(n) | Must shift all elements after |
| Delete at end | O(1) | Just reduce the length |
| Delete at middle/start | O(n) | Must shift all elements after |

---

## Python Lists (Dynamic Arrays)

Python's `list` is a dynamic array:

```python
# Creation
nums = [1, 2, 3, 4, 5]
empty = []

# Access — O(1)
first = nums[0]     # 1
last = nums[-1]     # 5
middle = nums[2]    # 3

# Slicing — O(k) where k is slice length
first_three = nums[:3]    # [1, 2, 3]
last_two = nums[-2:]      # [4, 5]
copy = nums[:]            # [1, 2, 3, 4, 5]

# Append — O(1) amortized
nums.append(6)            # [1, 2, 3, 4, 5, 6]

# Insert — O(n) ← shifting required
nums.insert(0, 0)         # [0, 1, 2, 3, 4, 5, 6]

# Delete — O(n) ← shifting required
nums.pop(0)               # removes first element
nums.remove(3)            # removes first occurrence of value 3

# List comprehensions — powerful Python shorthand
squares = [x**2 for x in range(10)]
evens = [x for x in nums if x % 2 == 0]
```

---

## Strings as Arrays of Characters

In Python, strings are immutable sequences of characters — like a read-only array of chars.

```python
s = "hello"
s[0]        # 'h'
s[-1]       # 'o'
len(s)      # 5
s[1:4]      # 'ell'

# You can't do: s[0] = 'H'  ← TypeError: strings are immutable
# To "modify" a string, create a new one:
s = 'H' + s[1:]   # "Hello"
```

Many interview problems are really string problems disguised as array problems.

---

## The Two-Pointer Technique

A pattern that comes up constantly in array and string problems. Instead of nested loops (O(n²)), use two indices that move toward each other (O(n)).

**Example: Check if a string is a palindrome**

```python
def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
```

No nested loops — one pass through the string.

---

## Go Slices

In Go, the built-in dynamic array is the **slice**. It's slightly more explicit than Python lists.

```go
// Create
nums := []int{1, 2, 3, 4, 5}
empty := []int{}
make_one := make([]int, 5)        // [0, 0, 0, 0, 0]
with_cap := make([]int, 0, 10)    // length 0, capacity 10

// Access
first := nums[0]
last := nums[len(nums)-1]

// Slice a slice
first_three := nums[:3]   // [1, 2, 3]
last_two := nums[3:]      // [4, 5]

// Append
nums = append(nums, 6)    // must reassign!

// Length and capacity
len(nums)  // 6
cap(nums)  // varies (Go doubles when needed)
```

**Important:** Slices are references. `b := a` makes `b` point to the same underlying array. Use `copy(b, a)` for an independent copy.

---

## This Week's Practice Problems

1. Find the maximum value in an unsorted array — O(n) solution only
2. Reverse an array in-place (without creating a new one)
3. Check if two strings are anagrams of each other
4. Find all pairs in an array that sum to a target value
5. Move all zeros to the end of an array without changing the order of non-zero elements

These are all LeetCode Easy–Medium level. Try them yourself before looking at solutions.
