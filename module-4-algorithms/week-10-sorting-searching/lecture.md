# Week 10 — Sorting, Searching & Big-O

## Why Algorithms?

Data structures are containers. Algorithms are the operations we perform on them. Sorting and searching are the two most fundamental operations in computer science — and the basis for everything from database queries to machine learning.

Before we sort, we need a language to compare algorithms.

---

## Big-O Notation

Big-O describes how an algorithm's runtime scales with input size `n`.

| Notation | Name | Example |
|----------|------|---------|
| O(1) | Constant | Array access by index |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Linear search |
| O(n log n) | Linearithmic | Merge sort, quicksort |
| O(n²) | Quadratic | Bubble sort, insertion sort |
| O(2ⁿ) | Exponential | Brute-force subset enumeration |
| O(n!) | Factorial | Brute-force permutations |

**Key rules:**
1. Drop constants: O(2n) = O(n)
2. Drop lower-order terms: O(n² + n) = O(n²)
3. We measure worst case by default (unless stated otherwise)

**Intuition for log n:** If you can cut the problem in half at each step, it's O(log n). A million-element array requires at most ~20 halvings. log₂(1,000,000) ≈ 20.

---

## Sorting Algorithms

### Bubble Sort — O(n²)

Repeatedly swap adjacent elements if they're in the wrong order. Bubbles large elements to the end.

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
```

Simple to understand. Never used in practice — too slow.

---

### Selection Sort — O(n²)

Find the minimum element, swap it to position 0. Find the next minimum, swap to position 1. Repeat.

```python
def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
```

Makes exactly n-1 swaps (fewer than bubble). Still O(n²).

---

### Insertion Sort — O(n²), but O(n) for nearly sorted data

Take each element and insert it into its correct position among the already-sorted elements to its left.

```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
```

**Useful in practice** for small arrays (< 20 elements). Many real sort implementations use insertion sort for small subarrays.

---

### Merge Sort — O(n log n)

**Divide and conquer:** split the array in half, sort each half recursively, then merge the two sorted halves.

```
[38, 27, 43, 3, 9, 82, 10]
       ↙            ↘
[38, 27, 43]     [3, 9, 82, 10]
   ↙    ↘           ↙      ↘
[38] [27,43]    [3,9]    [82,10]
      ↓              ↓
   [27,38]        [3,9]
        ↘        ↙
        [27, 38, 43]    [3, 9, 10, 82]
                 ↘     ↙
          [3, 9, 10, 27, 38, 43, 82]
```

Merge sort is **stable** (equal elements stay in original order) and **guaranteed O(n log n)** in all cases. Downside: O(n) extra memory for the merge step.

---

### Quicksort — O(n log n) average, O(n²) worst case

Choose a **pivot**, partition the array so everything smaller is left of pivot and everything larger is right. Recurse on both halves.

```python
def quicksort(arr, low, high):
    if low < high:
        pivot_idx = partition(arr, low, high)
        quicksort(arr, low, pivot_idx - 1)
        quicksort(arr, pivot_idx + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
```

Quicksort is **in-place** (O(log n) stack space). In practice, it's often faster than merge sort due to cache efficiency. Python's built-in `sorted()` and `list.sort()` use **Timsort** (a hybrid of merge sort and insertion sort).

---

## Sorting Algorithm Summary

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quicksort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |

---

## Binary Search — O(log n)

Binary search only works on a **sorted** array. It eliminates half the remaining candidates at each step.

```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2   # avoid integer overflow
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1   # not found
```

**Why `left + (right - left) // 2` instead of `(left + right) // 2`?**  
In some languages (C, Java), `left + right` can overflow. Python's integers are unbounded so it doesn't matter, but the safer form is good practice.

Binary search variants:
- Find the **leftmost** position where `arr[i] >= target`
- Find the **rightmost** position where `arr[i] <= target`
- Search in a rotated sorted array (interview classic)

---

## This Week's Practice Problems

1. Implement merge sort and benchmark it against bubble sort for n=10,000
2. Implement binary search, then find the first and last position of a target
3. Search in a rotated sorted array (e.g., [4,5,6,7,0,1,2])
4. Find the kth largest element in an unsorted array (use a heap or quickselect)
5. Count inversions in an array (pairs where i < j but arr[i] > arr[j]) — use merge sort
