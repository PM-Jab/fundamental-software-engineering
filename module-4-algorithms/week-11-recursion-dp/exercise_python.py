"""
Week 11 Exercise — Recursion & Dynamic Programming
====================================================
Solve classic DP problems using both top-down (memoization) and
bottom-up (tabulation) approaches.

Run with:  python exercise_python.py
"""

from functools import lru_cache


# ===========================================================================
# TASK 1 — Fibonacci (Three Ways)
# ===========================================================================

def fib_recursive(n: int) -> int:
    """
    Naive recursive Fibonacci. O(2^n) time.
    Don't optimize — this is intentionally slow to demonstrate the problem.
    """
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memo(n: int, memo: dict = None) -> int:
    """
    Fibonacci with top-down memoization. O(n) time, O(n) space.
    """
    if memo is None:
        memo = {}
    # TODO: Check memo first, compute if not found, store result
    pass


def fib_dp(n: int) -> int:
    """
    Fibonacci with bottom-up DP. O(n) time, O(1) space.
    (Use the two-variable rolling approach — no array needed.)
    """
    if n <= 1:
        return n
    # TODO: Use a, b = 0, 1 and roll forward n-1 times
    pass


# ===========================================================================
# TASK 2 — Climbing Stairs
# ===========================================================================

def climb_stairs(n: int) -> int:
    """
    You're climbing a staircase with n steps.
    Each time you can climb 1 or 2 steps.
    Count the number of distinct ways to reach the top.

    This is exactly Fibonacci!
    climb_stairs(1) = 1
    climb_stairs(2) = 2  (1+1 or 2)
    climb_stairs(3) = 3  (1+1+1, 1+2, 2+1)
    climb_stairs(4) = 5
    climb_stairs(5) = 8

    Use bottom-up DP.
    """
    # TODO: dp[i] = dp[i-1] + dp[i-2]
    # Base: dp[1] = 1, dp[2] = 2
    pass


# ===========================================================================
# TASK 3 — Maximum Subarray (Kadane's Algorithm)
# ===========================================================================

def max_subarray(nums: list[int]) -> int:
    """
    Find the contiguous subarray with the largest sum. Return the sum.

    Kadane's Algorithm: O(n) time, O(1) space.

    Key insight (DP): At each position, either extend the previous subarray
    or start a new one, whichever is bigger.

    dp[i] = max(nums[i], dp[i-1] + nums[i])

    Since we only need the previous value, use a single variable.

    Examples:
        max_subarray([-2,1,-3,4,-1,2,1,-5,4])  →  6  (subarray [4,-1,2,1])
        max_subarray([1])                         →  1
        max_subarray([-1,-2,-3])                  →  -1  (all negative: take largest)
    """
    # TODO:
    # current_max = nums[0], global_max = nums[0]
    # For each num from index 1:
    #   current_max = max(num, current_max + num)
    #   global_max = max(global_max, current_max)
    pass


# ===========================================================================
# TASK 4 — Coin Change
# ===========================================================================

def coin_change(coins: list[int], amount: int) -> int:
    """
    Find the minimum number of coins needed to make up the amount.
    Return -1 if it's impossible.

    Example:
        coin_change([1, 5, 11], 15)  →  3  (5+5+5)  NOT (11+1+1+1+1) = 5
        coin_change([1, 5, 11], 11)  →  1  (11)
        coin_change([2], 3)          →  -1  (impossible)

    Bottom-up DP:
    - dp[i] = minimum coins to make amount i
    - dp[0] = 0 (0 coins for amount 0)
    - dp[i] = min(dp[i - coin] + 1) for all coins where coin <= i
    - Initialize all dp[i] = infinity (impossible)
    """
    # TODO: Build dp table of size amount + 1
    # For each amount from 1 to amount:
    #   For each coin:
    #     If coin <= i: dp[i] = min(dp[i], dp[i - coin] + 1)
    # Return dp[amount] if not infinity, else -1
    pass


# ===========================================================================
# TASK 5 — House Robber
# ===========================================================================

def house_robber(nums: list[int]) -> int:
    """
    You are a robber planning to rob houses along a street.
    nums[i] is the money in house i.
    Adjacent houses have security connections — you can't rob two in a row.
    Return the maximum money you can rob.

    Examples:
        house_robber([1, 2, 3, 1])       →  4  (rob houses 0 and 2: 1+3)
        house_robber([2, 7, 9, 3, 1])    →  12  (rob houses 0, 2, 4: 2+9+1)
        house_robber([2, 1, 1, 2])       →  4  (rob houses 0 and 3: 2+2)

    DP:
    - dp[i] = max money robbing houses 0..i
    - dp[0] = nums[0]
    - dp[1] = max(nums[0], nums[1])
    - dp[i] = max(dp[i-1], dp[i-2] + nums[i])

    Optimize space: only need last two values.
    """
    # TODO: Rolling two-variable approach (no array needed)
    pass


# ===========================================================================
# TASK 6 — Longest Increasing Subsequence (LIS)
# ===========================================================================

def longest_increasing_subsequence(nums: list[int]) -> int:
    """
    Find the length of the longest strictly increasing subsequence.
    A subsequence doesn't need to be contiguous.

    Examples:
        lis([10, 9, 2, 5, 3, 7, 101, 18])   →  4  (2, 3, 7, 101 or 2, 5, 7, 101)
        lis([0, 1, 0, 3, 2, 3])              →  4  (0, 1, 2, 3)
        lis([7, 7, 7, 7])                     →  1

    O(n²) DP approach:
    - dp[i] = length of LIS ending at index i
    - dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i]
    - Answer = max(dp)
    """
    if not nums:
        return 0
    # TODO: Initialize dp = [1] * len(nums) (each element is a LIS of length 1)
    # For each i, check all j < i
    # If nums[j] < nums[i]: dp[i] = max(dp[i], dp[j] + 1)
    # Return max(dp)
    pass


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 11 Tests")
    print("=" * 50)

    # Task 1 — Fibonacci
    fib_answers = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    for n, expected in enumerate(fib_answers):
        assert fib_memo(n) == expected, f"fib_memo({n}) failed"
        assert fib_dp(n) == expected, f"fib_dp({n}) failed"
    print("✓ Task 1: fib_memo() and fib_dp()")

    # Task 2 — Climbing Stairs
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    print("✓ Task 2: climb_stairs()")

    # Task 3 — Maximum Subarray
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([1]) == 1
    assert max_subarray([-1, -2, -3]) == -1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    print("✓ Task 3: max_subarray()")

    # Task 4 — Coin Change
    assert coin_change([1, 5, 11], 15) == 3
    assert coin_change([1, 5, 11], 11) == 1
    assert coin_change([2], 3) == -1
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([1], 0) == 0
    print("✓ Task 4: coin_change()")

    # Task 5 — House Robber
    assert house_robber([1, 2, 3, 1]) == 4
    assert house_robber([2, 7, 9, 3, 1]) == 12
    assert house_robber([2, 1, 1, 2]) == 4
    assert house_robber([1]) == 1
    print("✓ Task 5: house_robber()")

    # Task 6 — LIS
    assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert longest_increasing_subsequence([0, 1, 0, 3, 2, 3]) == 4
    assert longest_increasing_subsequence([7, 7, 7, 7]) == 1
    assert longest_increasing_subsequence([1]) == 1
    print("✓ Task 6: longest_increasing_subsequence()")

    print()
    print("All tests passed! 🎉")
    print()
    print("MODULE 4 COMPLETE — You can now analyze, implement, and")
    print("optimize algorithms. That's real computer science.")
    print("Commit and tag: git tag v4-complete")


if __name__ == "__main__":
    run_tests()
