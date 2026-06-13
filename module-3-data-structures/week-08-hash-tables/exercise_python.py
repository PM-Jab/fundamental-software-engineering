"""
Week 8 Exercise — Hash Tables
================================
Build a hash table from scratch, then solve hash-table problems.

Run with:  python exercise_python.py
"""

from collections import defaultdict


# ===========================================================================
# TASK 1 — Build a HashTable from scratch
# ===========================================================================

class HashTable:
    """
    A simple hash table using chaining for collision resolution.
    """

    def __init__(self, capacity: int = 8):
        self.capacity = capacity
        self.size = 0
        # Each bucket is a list of (key, value) pairs
        self.buckets: list[list] = [[] for _ in range(self.capacity)]

    def _hash(self, key) -> int:
        """Return the bucket index for a given key."""
        return hash(key) % self.capacity

    def set(self, key, value) -> None:
        """
        Insert or update key-value pair.
        If key already exists, update its value.
        If load factor > 0.75 after insertion, call self._resize().
        """
        # TODO:
        # 1. Find the bucket: self.buckets[self._hash(key)]
        # 2. Search the bucket for an existing (key, value) pair
        # 3. If found: update the value
        # 4. If not found: append (key, value) and increment self.size
        # 5. If self.size / self.capacity > 0.75: self._resize()
        pass

    def get(self, key, default=None):
        """Return value for key, or default if not found."""
        # TODO: Hash key, search bucket chain
        pass

    def delete(self, key) -> bool:
        """Remove key-value pair. Return True if found, False if not."""
        # TODO: Hash key, search and remove from bucket
        pass

    def __contains__(self, key) -> bool:
        """Support 'key in table' syntax."""
        return self.get(key) is not None

    def _resize(self) -> None:
        """Double capacity and rehash all items."""
        # TODO:
        # 1. Save old buckets
        # 2. Double self.capacity
        # 3. Reset self.buckets and self.size to 0
        # 4. Re-insert every (key, value) from old buckets using self.set()
        pass

    def keys(self) -> list:
        """Return all keys."""
        result = []
        for bucket in self.buckets:
            for key, _ in bucket:
                result.append(key)
        return result

    def items(self) -> list:
        """Return all (key, value) pairs."""
        result = []
        for bucket in self.buckets:
            result.extend(bucket)
        return result

    def __len__(self) -> int:
        return self.size


# ===========================================================================
# TASK 2 — Group Anagrams
# ===========================================================================

def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Group strings that are anagrams of each other.

    Two strings are anagrams if they have the same characters in any order.

    Args:
        strs: List of strings

    Returns:
        List of groups (each group is a list of anagrams)

    Example:
        group_anagrams(["eat","tea","tan","ate","nat","bat"])
        → [["bat"], ["nat","tan"], ["ate","eat","tea"]]
        (order within groups and between groups doesn't matter)

    Key insight: Two words are anagrams ↔ their sorted letters are identical.
    sorted("eat") == sorted("tea") == sorted("ate") == "aet"
    """
    # TODO: Use a defaultdict(list)
    # Key: tuple(sorted(word))
    # Value: list of words with that sorted key
    pass


# ===========================================================================
# TASK 3 — Longest Substring Without Repeating Characters
# ===========================================================================

def length_of_longest_substring(s: str) -> int:
    """
    Find the length of the longest substring that contains no repeating characters.

    Must run in O(n) time.

    Examples:
        length_of_longest_substring("abcabcbb")  →  3  ("abc")
        length_of_longest_substring("bbbbb")     →  1  ("b")
        length_of_longest_substring("pwwkew")    →  3  ("wke")
        length_of_longest_substring("")          →  0

    Use a sliding window + hash map:
    - left pointer marks the start of the current window
    - char_index maps each character to its most recent index
    - When we see a duplicate, move left pointer past the previous occurrence
    """
    # TODO: Sliding window approach
    # char_last_seen = {}  # char → last index seen
    # left = 0, max_len = 0
    # For each right, char in enumerate(s):
    #   If char in char_last_seen and char_last_seen[char] >= left:
    #     left = char_last_seen[char] + 1
    #   char_last_seen[char] = right
    #   max_len = max(max_len, right - left + 1)
    pass


# ===========================================================================
# TASK 4 — Subarray Sum Equals K
# ===========================================================================

def subarray_sum(nums: list[int], k: int) -> int:
    """
    Count the number of subarrays (contiguous) that sum to exactly k.

    Must run in O(n) time.

    Example:
        subarray_sum([1, 1, 1], 2)           →  2  ([1,1] starting at 0 and 1)
        subarray_sum([1, 2, 3], 3)           →  2  ([3] and [1,2])
        subarray_sum([1, -1, 1, -1, 1], 0)  →  4

    Key insight: Use prefix sums + a hash map.
    prefix_sum[i] = sum of nums[0..i]
    A subarray nums[j..i] sums to k if prefix_sum[i] - prefix_sum[j-1] == k
    Which means: prefix_sum[j-1] == prefix_sum[i] - k

    Store how many times each prefix sum has occurred.
    """
    # TODO:
    # count = 0, prefix_sum = 0
    # seen = {0: 1}  # sum 0 seen once (before any element)
    # For each num:
    #   prefix_sum += num
    #   count += seen.get(prefix_sum - k, 0)
    #   seen[prefix_sum] = seen.get(prefix_sum, 0) + 1
    pass


# ===========================================================================
# TASK 5 — Two-Sum Variant: Return All Pairs
# ===========================================================================

def find_all_pairs(nums: list[int], target: int) -> list[tuple[int, int]]:
    """
    Return all unique pairs (a, b) where a + b == target and a <= b.
    Each number can only be used once (by index), but duplicates in nums are okay.

    Args:
        nums: List of integers (may have duplicates)
        target: Target sum

    Returns:
        Sorted list of unique value-pairs (a, b) where a <= b

    Example:
        find_all_pairs([1, 5, 3, 3, 2, 4], 6)  →  [(1, 5), (2, 4), (3, 3)]
        find_all_pairs([0, 0, 0], 0)            →  [(0, 0)]
    """
    # TODO: Use a set to track seen values and a set for result pairs
    # To avoid duplicates, store pairs as (min, max)
    pass


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 8 Tests")
    print("=" * 50)

    # Task 1 — HashTable
    ht = HashTable()
    ht.set("name", "Alice")
    ht.set("age", 20)
    ht.set("major", "CS")
    assert ht.get("name") == "Alice"
    assert ht.get("age") == 20
    assert ht.get("missing", "default") == "default"
    assert len(ht) == 3
    ht.set("name", "Bob")  # update
    assert ht.get("name") == "Bob"
    assert len(ht) == 3    # size unchanged
    ht.delete("age")
    assert ht.get("age") is None
    assert len(ht) == 2
    # Test resizing (add 10 items)
    for i in range(10):
        ht.set(f"key{i}", i)
    assert ht.get("key5") == 5
    print("✓ Task 1: HashTable")

    # Task 2 — Group Anagrams
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    # Sort each group and the list of groups for comparison
    result_sorted = sorted([sorted(g) for g in result])
    expected = sorted([sorted(g) for g in [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]])
    assert result_sorted == expected, f"Got {result_sorted}"
    print("✓ Task 2: group_anagrams()")

    # Task 3 — Longest Substring
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring("abcdef") == 6
    print("✓ Task 3: length_of_longest_substring()")

    # Task 4 — Subarray Sum
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1, -1, 1, -1, 1], 0) == 4
    print("✓ Task 4: subarray_sum()")

    # Task 5 — All Pairs
    assert find_all_pairs([1, 5, 3, 3, 2, 4], 6) == [(1, 5), (2, 4), (3, 3)]
    assert find_all_pairs([0, 0, 0], 0) == [(0, 0)]
    assert find_all_pairs([1, 2, 3], 10) == []
    print("✓ Task 5: find_all_pairs()")

    print()
    print("All tests passed! 🎉")


if __name__ == "__main__":
    run_tests()
