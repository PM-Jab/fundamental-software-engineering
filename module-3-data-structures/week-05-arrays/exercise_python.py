"""
Week 5 Exercise — Arrays & Strings
=====================================
Build a DynamicArray class from scratch, then solve array problems.

Run with:  python exercise_python.py
"""

from typing import Any


# ===========================================================================
# TASK 1 — Build a DynamicArray from scratch
# ===========================================================================
# We'll simulate how Python lists actually work under the hood.
# Use a fixed-size list as the backing store and resize when needed.

class DynamicArray:
    """
    A dynamic array (like Python list) built from scratch.
    Internally uses a fixed-capacity list that doubles when full.
    """

    def __init__(self):
        self._capacity = 2          # start small to trigger resizing early
        self._length = 0
        self._data = [None] * self._capacity

    def __len__(self) -> int:
        """Return the number of elements."""
        return self._length

    def __getitem__(self, index: int) -> Any:
        """
        Return element at index. Support negative indexing.
        Raise IndexError if out of bounds.
        """
        # TODO: Normalize negative index (e.g., -1 → self._length - 1)
        # Then check bounds, then return self._data[index]
        pass

    def append(self, value: Any) -> None:
        """
        Add value to the end.
        If at capacity, resize first (double the capacity).
        """
        # TODO:
        # 1. If self._length == self._capacity: call self._resize()
        # 2. Store value at self._data[self._length]
        # 3. Increment self._length
        pass

    def insert(self, index: int, value: Any) -> None:
        """
        Insert value at given index. Shift elements right to make room.
        Raise IndexError if index is out of bounds.
        """
        # TODO:
        # 1. Bounds check (index must be 0 <= index <= self._length)
        # 2. Resize if needed
        # 3. Shift elements from index onwards one position to the right
        # 4. Place value at index
        # 5. Increment self._length
        pass

    def delete(self, index: int) -> Any:
        """
        Remove and return element at index. Shift elements left to fill gap.
        Raise IndexError if out of bounds.
        """
        # TODO:
        # 1. Bounds check
        # 2. Store the value to return
        # 3. Shift elements from index+1 onwards one position to the left
        # 4. Set last slot to None (cleanup)
        # 5. Decrement self._length
        # 6. Return stored value
        pass

    def _resize(self) -> None:
        """Double the capacity and copy elements to new backing store."""
        # TODO:
        # 1. Double self._capacity
        # 2. Create new list of new capacity filled with None
        # 3. Copy elements from self._data to new list
        # 4. Replace self._data with the new list
        pass

    def __repr__(self) -> str:
        elements = [self._data[i] for i in range(self._length)]
        return f"DynamicArray({elements})"


# ===========================================================================
# TASK 2 — Two Sum
# ===========================================================================

def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Given an array of integers and a target, return the indices of the
    two numbers that add up to the target.
    Assume exactly one solution exists. Each input used at most once.

    Must run in O(n) time — no nested loops.
    Hint: use a dictionary to remember what you've seen.

    Args:
        nums: List of integers
        target: Target sum

    Returns:
        [i, j] where nums[i] + nums[j] == target

    Example:
        two_sum([2, 7, 11, 15], 9)  →  [0, 1]  (2 + 7 = 9)
        two_sum([3, 2, 4], 6)       →  [1, 2]  (2 + 4 = 6)
    """
    # TODO: Use a hash map: {value: index}
    # For each num, check if (target - num) is already in the map
    pass


# ===========================================================================
# TASK 3 — Move Zeros
# ===========================================================================

def move_zeros(nums: list[int]) -> None:
    """
    Move all zeros to the end while preserving the relative order
    of non-zero elements. Modify in-place — do not return a new list.

    Must run in O(n) time.
    Hint: two-pointer technique.

    Args:
        nums: List of integers (modified in place)

    Example:
        nums = [0, 1, 0, 3, 12]
        move_zeros(nums)
        # nums is now [1, 3, 12, 0, 0]
    """
    # TODO: Use a write pointer that tracks where the next non-zero goes
    # First pass: move all non-zeros forward
    # Second pass: fill remaining slots with zeros
    pass


# ===========================================================================
# TASK 4 — Longest Consecutive Sequence
# ===========================================================================

def longest_consecutive(nums: list[int]) -> int:
    """
    Given an unsorted array, find the length of the longest consecutive
    integers sequence.

    Must run in O(n) time.
    Hint: convert to a set, then find sequence starts.

    Args:
        nums: List of integers (may have duplicates)

    Returns:
        Length of the longest consecutive sequence

    Example:
        longest_consecutive([100, 4, 200, 1, 3, 2])  →  4  (1,2,3,4)
        longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1])  →  9
    """
    # TODO:
    # 1. Convert to a set (O(n), enables O(1) lookups)
    # 2. For each number, only start counting if (num-1) is NOT in the set
    #    (this means it's the start of a sequence)
    # 3. Count how long the sequence extends
    # 4. Track the maximum length
    pass


# ===========================================================================
# TASK 5 — Rotate Array
# ===========================================================================

def rotate(nums: list[int], k: int) -> None:
    """
    Rotate the array to the right by k steps, in-place.

    Must run in O(n) time and O(1) extra space.
    Hint: reverse the whole array, then reverse each part.

    Args:
        nums: List of integers (modified in place)
        k: Number of steps to rotate right

    Example:
        nums = [1, 2, 3, 4, 5, 6, 7], k = 3
        rotate(nums, 3)
        # nums is now [5, 6, 7, 1, 2, 3, 4]

    Explanation:
        Rotating right by 3: the last 3 elements move to the front.
    """
    # TODO:
    # Key insight: rotate right by k = reverse all, then reverse [0:k], then reverse [k:]
    # 1. Normalize k: k = k % len(nums)
    # 2. Define a helper: def reverse(arr, start, end)
    # 3. Apply the three-reversal trick
    pass


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 5 Tests")
    print("=" * 50)

    # Task 1 — DynamicArray
    da = DynamicArray()
    assert len(da) == 0
    da.append(10)
    da.append(20)
    da.append(30)
    assert len(da) == 3
    assert da[0] == 10
    assert da[-1] == 30
    da.insert(1, 15)
    assert da[1] == 15
    assert len(da) == 4
    removed = da.delete(0)
    assert removed == 10
    assert da[0] == 15
    # Test resizing (start capacity is 2, so 3+ items triggers resize)
    big = DynamicArray()
    for i in range(10):
        big.append(i)
    assert len(big) == 10
    assert big[9] == 9
    print("✓ Task 1: DynamicArray")

    # Task 2 — Two Sum
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    print("✓ Task 2: two_sum()")

    # Task 3 — Move Zeros
    nums = [0, 1, 0, 3, 12]
    move_zeros(nums)
    assert nums == [1, 3, 12, 0, 0]
    nums2 = [0]
    move_zeros(nums2)
    assert nums2 == [0]
    print("✓ Task 3: move_zeros()")

    # Task 4 — Longest Consecutive
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    print("✓ Task 4: longest_consecutive()")

    # Task 5 — Rotate
    nums3 = [1, 2, 3, 4, 5, 6, 7]
    rotate(nums3, 3)
    assert nums3 == [5, 6, 7, 1, 2, 3, 4]
    nums4 = [-1, -100, 3, 99]
    rotate(nums4, 2)
    assert nums4 == [3, 99, -1, -100]
    print("✓ Task 5: rotate()")

    print()
    print("All tests passed! 🎉")


if __name__ == "__main__":
    run_tests()
