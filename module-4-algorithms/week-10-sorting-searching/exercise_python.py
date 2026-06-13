"""
Week 10 Exercise — Sorting & Searching
=========================================
Implement sorting algorithms from scratch and analyze their performance.

Run with:  python exercise_python.py
"""

import time
import random


# ===========================================================================
# TASK 1 — Implement All Four Sorting Algorithms
# ===========================================================================

def bubble_sort(arr: list) -> list:
    """
    Sort using bubble sort. Return a new sorted list (don't modify original).
    Time: O(n²). Optimize: stop early if no swaps in a pass.
    """
    arr = arr.copy()
    n = len(arr)
    # TODO: Outer loop n times
    # Inner loop: compare adjacent pairs, swap if out of order
    # Optimization: track if any swap happened; if not, already sorted → break
    pass


def selection_sort(arr: list) -> list:
    """Sort using selection sort. Return a new sorted list."""
    arr = arr.copy()
    # TODO: For each position i, find minimum in arr[i:], swap to position i
    pass


def insertion_sort(arr: list) -> list:
    """Sort using insertion sort. Return a new sorted list."""
    arr = arr.copy()
    # TODO: For each element, shift it left until it's in correct position
    pass


def merge_sort(arr: list) -> list:
    """
    Sort using merge sort. Return a new sorted list.
    Time: O(n log n). Space: O(n).
    """
    # TODO:
    # Base case: len(arr) <= 1 → return arr
    # Split: mid = len(arr) // 2
    # Recurse: left = merge_sort(arr[:mid]), right = merge_sort(arr[mid:])
    # Merge: return merge(left, right)
    pass


def merge(left: list, right: list) -> list:
    """
    Merge two sorted lists into one sorted list.
    """
    # TODO: Two-pointer merge
    # result = [], i = j = 0
    # While both have elements: take the smaller one
    # Append remaining elements from whichever list isn't exhausted
    pass


def quicksort(arr: list) -> list:
    """
    Sort using quicksort. Return a new sorted list.
    Use the last element as pivot (Lomuto partition scheme).
    Time: O(n log n) average, O(n²) worst case.
    """
    arr = arr.copy()
    _quicksort(arr, 0, len(arr) - 1)
    return arr


def _quicksort(arr: list, low: int, high: int) -> None:
    """In-place quicksort helper."""
    # TODO: If low < high:
    #   pivot_idx = _partition(arr, low, high)
    #   _quicksort(arr, low, pivot_idx - 1)
    #   _quicksort(arr, pivot_idx + 1, high)
    pass


def _partition(arr: list, low: int, high: int) -> int:
    """
    Lomuto partition: pivot = arr[high].
    Move all elements smaller than pivot to the left.
    Place pivot in its correct sorted position.
    Return the pivot's final index.
    """
    # TODO:
    # pivot = arr[high]
    # i = low - 1
    # For j in range(low, high):
    #   if arr[j] <= pivot: i++, swap arr[i] and arr[j]
    # Swap arr[i+1] and arr[high]
    # Return i + 1
    pass


# ===========================================================================
# TASK 2 — Binary Search
# ===========================================================================

def binary_search(arr: list[int], target: int) -> int:
    """
    Return the index of target in sorted array arr.
    Return -1 if not found.
    Time: O(log n).
    """
    # TODO: left = 0, right = len(arr) - 1
    # While left <= right:
    #   mid = left + (right - left) // 2
    #   Compare arr[mid] to target, adjust left/right
    pass


def binary_search_leftmost(arr: list[int], target: int) -> int:
    """
    Return the index of the LEFTMOST occurrence of target.
    Return -1 if not found.

    Example: binary_search_leftmost([1, 2, 2, 2, 3], 2) → 1
    """
    # TODO: Standard binary search but when arr[mid] == target,
    # don't return yet — set result = mid, then continue searching left
    pass


def binary_search_rightmost(arr: list[int], target: int) -> int:
    """
    Return the index of the RIGHTMOST occurrence of target.
    Return -1 if not found.

    Example: binary_search_rightmost([1, 2, 2, 2, 3], 2) → 3
    """
    # TODO: Same idea but continue searching right when found
    pass


# ===========================================================================
# TASK 3 — Search in Rotated Sorted Array
# ===========================================================================

def search_rotated(nums: list[int], target: int) -> int:
    """
    Search for target in a sorted array that has been rotated at some pivot.
    Return the index, or -1 if not found.

    Example:
        [4, 5, 6, 7, 0, 1, 2], target=0  →  4
        [4, 5, 6, 7, 0, 1, 2], target=3  →  -1
        [1], target=0                     →  -1

    Key insight: even in a rotated array, one half is always sorted.
    Use that half to determine which side to search.

    Must be O(log n).
    """
    # TODO:
    # left, right = 0, len(nums) - 1
    # While left <= right:
    #   mid = (left + right) // 2
    #   If nums[mid] == target: return mid
    #   If nums[left] <= nums[mid]:  (left half is sorted)
    #     If nums[left] <= target < nums[mid]: search left
    #     Else: search right
    #   Else: (right half is sorted)
    #     If nums[mid] < target <= nums[right]: search right
    #     Else: search left
    pass


# ===========================================================================
# TASK 4 — Benchmark
# ===========================================================================

def benchmark_sorts(n: int = 5000) -> None:
    """
    Generate a random array of n integers and time each sort algorithm.
    Print the results.
    """
    arr = [random.randint(0, n * 10) for _ in range(n)]

    algorithms = [
        ("Bubble Sort", bubble_sort),
        ("Selection Sort", selection_sort),
        ("Insertion Sort", insertion_sort),
        ("Merge Sort", merge_sort),
        ("Quicksort", quicksort),
        ("Python built-in sorted()", sorted),
    ]

    print(f"\nBenchmark: sorting {n} random integers")
    print("-" * 45)

    for name, func in algorithms:
        start = time.perf_counter()
        result = func(arr)
        elapsed = time.perf_counter() - start
        # Verify correctness
        assert result == sorted(arr), f"{name} produced incorrect output!"
        print(f"{name:<30} {elapsed * 1000:.2f} ms")


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 10 Tests")
    print("=" * 50)

    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [1],
        [],
        [3, 1, 4, 1, 5, 9, 2, 6],
        [5, 4, 3, 2, 1],    # reverse sorted
        [1, 2, 3, 4, 5],    # already sorted
    ]

    for name, func in [
        ("bubble_sort", bubble_sort),
        ("selection_sort", selection_sort),
        ("insertion_sort", insertion_sort),
        ("merge_sort", merge_sort),
        ("quicksort", quicksort),
    ]:
        for arr in test_cases:
            assert func(arr) == sorted(arr), f"{name} failed on {arr}"
        print(f"✓ {name}")

    # Binary search
    sorted_arr = [1, 3, 5, 7, 9, 11, 13, 15]
    assert binary_search(sorted_arr, 7) == 3
    assert binary_search(sorted_arr, 1) == 0
    assert binary_search(sorted_arr, 15) == 7
    assert binary_search(sorted_arr, 4) == -1
    assert binary_search([], 1) == -1
    print("✓ binary_search()")

    arr_with_dups = [1, 2, 2, 2, 3, 4]
    assert binary_search_leftmost(arr_with_dups, 2) == 1
    assert binary_search_rightmost(arr_with_dups, 2) == 3
    assert binary_search_leftmost(arr_with_dups, 5) == -1
    print("✓ binary_search_leftmost() and _rightmost()")

    # Rotated search
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search_rotated([1], 0) == -1
    assert search_rotated([1, 3], 3) == 1
    print("✓ search_rotated()")

    print()
    print("All tests passed! 🎉")

    # Run benchmark
    benchmark_sorts()


if __name__ == "__main__":
    run_tests()
