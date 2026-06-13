# Week 11 — Recursion, Divide & Conquer, and Dynamic Programming

## Recursion

A function is recursive if it calls itself. Every recursive solution has two parts:

1. **Base case** — the simplest input where you return directly (no more recursion)
2. **Recursive case** — reduce the problem toward the base case

```python
def factorial(n):
    if n == 0:         # base case
        return 1
    return n * factorial(n - 1)   # recursive case
```

**The call stack:** Every function call uses stack memory. Deep recursion can cause a **stack overflow**. Python's default recursion limit is 1000 calls. Go has a larger default but is still limited.

**Thinking recursively:** Ask yourself: "If I had a magic function that already solved this for n-1 (or half the array, or the left subtree), what would I need to add to solve it for n?"

---

## Divide and Conquer

A strategy where you:
1. **Divide** the problem into smaller subproblems
2. **Conquer** each subproblem recursively
3. **Combine** the results

You've already used this: merge sort splits the array, sorts each half, merges. Binary search halves the search space at each step.

**Example: Maximum Subarray Sum (Kadane's Algorithm)**

But first, the divide-and-conquer version:
```python
def max_subarray_dc(arr, left, right):
    if left == right:
        return arr[left]
    mid = (left + right) // 2
    left_max = max_subarray_dc(arr, left, mid)
    right_max = max_subarray_dc(arr, mid + 1, right)
    cross_max = max_crossing_sum(arr, left, mid, right)
    return max(left_max, right_max, cross_max)
```

This O(n log n) solution exists, but Kadane's O(n) approach is better — which leads us to dynamic programming.

---

## Dynamic Programming

**Dynamic programming (DP)** solves problems by breaking them into overlapping subproblems and storing results so we never compute the same thing twice.

There are two approaches:

### Top-Down (Memoization)
Write the recursive solution, then add a cache to avoid recomputation.

```python
# Fibonacci — naive recursive: O(2^n)
def fib(n):
    if n <= 1: return n
    return fib(n - 1) + fib(n - 2)

# fib(5) calls fib(3) twice, fib(2) three times, etc.

# With memoization: O(n)
def fib_memo(n, memo={}):
    if n in memo: return memo[n]
    if n <= 1: return n
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]

# Python's functools.lru_cache does this automatically:
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1: return n
    return fib(n - 1) + fib(n - 2)
```

### Bottom-Up (Tabulation)
Build the solution from the smallest subproblems up.

```python
def fib_dp(n):
    if n <= 1: return n
    dp = [0] * (n + 1)
    dp[0] = 0
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]

# Even more space-efficient:
def fib_opt(n):
    if n <= 1: return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```

---

## When to Use DP

Ask these questions:
1. Does the problem ask for an **optimal value** (maximum, minimum, longest, shortest)?
2. Can the problem be broken into **overlapping subproblems**?
3. Do the subproblem solutions **combine** to form the answer?

If yes to all three: DP.

**Classic DP problems:**

| Problem | State | Transition |
|---------|-------|------------|
| Fibonacci | `dp[i]` = ith number | `dp[i] = dp[i-1] + dp[i-2]` |
| Climbing Stairs | `dp[i]` = ways to reach step i | `dp[i] = dp[i-1] + dp[i-2]` |
| Coin Change | `dp[i]` = min coins for amount i | `dp[i] = min(dp[i - coin] + 1)` |
| Longest Common Subseq | `dp[i][j]` = LCS of first i, j chars | 2D table |
| 0/1 Knapsack | `dp[i][w]` = max value with i items, weight w | 2D table |

---

## The Greedy Approach

A **greedy algorithm** makes the locally optimal choice at each step, hoping it leads to a global optimum. No backtracking.

Greedy works when the problem has the **greedy choice property**: a local optimum leads to a global optimum.

```python
# Coin change with standard US coins (25, 10, 5, 1)
# Greedy works here: always take the largest coin you can
def coin_change_greedy(amount, coins=[25, 10, 5, 1]):
    result = []
    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            result.append(coin)
            amount -= coin
    return result
```

**Greedy fails for arbitrary coin systems.** For coins [1, 3, 4] and amount 6: greedy gives [4, 1, 1] (3 coins), but optimal is [3, 3] (2 coins). Use DP instead.

---

## This Week's Practice Problems

1. Climbing stairs: count distinct ways to reach the top taking 1 or 2 steps at a time
2. Maximum subarray (Kadane's algorithm) — O(n) DP
3. Coin change: find the minimum number of coins to make a given amount
4. Longest increasing subsequence (LIS)
5. House robber: maximize money stolen from houses such that no two adjacent houses are robbed
