// Week 11 Bonus — Recursion & Dynamic Programming (Go)
// ======================================================
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"strings"
)

// ===========================================================================
// TASK 1 — Fibonacci (Memo + DP)
// ===========================================================================

func fibMemo(n int, memo map[int]int) int {
	if memo == nil {
		memo = make(map[int]int)
	}
	// TODO: Check memo, recurse and store
	if n <= 1 {
		return n
	}
	return 0 // replace
}

func fibDP(n int) int {
	if n <= 1 {
		return n
	}
	// TODO: Rolling two-variable approach
	return 0
}

// ===========================================================================
// TASK 2 — Climbing Stairs
// ===========================================================================

func climbStairs(n int) int {
	// TODO: Same as Fibonacci
	return 0
}

// ===========================================================================
// TASK 3 — Maximum Subarray (Kadane's)
// ===========================================================================

func maxSubarray(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	// TODO: Kadane's algorithm
	return 0
}

// ===========================================================================
// TASK 4 — Coin Change
// ===========================================================================

func coinChange(coins []int, amount int) int {
	// TODO: Bottom-up DP
	// dp := make([]int, amount+1)
	// Fill with amount+1 as "infinity"
	// dp[0] = 0
	return 0
}

// ===========================================================================
// TASK 5 — House Robber
// ===========================================================================

func houseRobber(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	if len(nums) == 1 {
		return nums[0]
	}
	// TODO: Rolling two-variable DP
	return 0
}

// ===========================================================================
// TASK 6 — Longest Increasing Subsequence
// ===========================================================================

func longestIncreasingSubsequence(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	// TODO: dp[i] = LIS length ending at index i
	// Initialize all to 1
	// For each i, check all j < i
	return 0
}

// Helper: max of two ints
func max(a, b int) int {
	if a > b {
		return a
	}
	return b
}

// ===========================================================================
// TESTS
// ===========================================================================

func runTests() {
	passed, failed := 0, 0
	check := func(name string, got, want interface{}) {
		if fmt.Sprintf("%v", got) == fmt.Sprintf("%v", want) {
			fmt.Printf("✓ %s\n", name)
			passed++
		} else {
			fmt.Printf("✗ %s\n  got:  %v\n  want: %v\n", name, got, want)
			failed++
		}
	}

	// Task 1 — Fibonacci
	fibAnswers := []int{0, 1, 1, 2, 3, 5, 8, 13, 21, 34}
	for i, expected := range fibAnswers {
		check(fmt.Sprintf("fibMemo(%d)", i), fibMemo(i, nil), expected)
		check(fmt.Sprintf("fibDP(%d)", i), fibDP(i), expected)
	}

	// Task 2 — Climbing Stairs
	check("climbStairs(1)", climbStairs(1), 1)
	check("climbStairs(2)", climbStairs(2), 2)
	check("climbStairs(5)", climbStairs(5), 8)
	check("climbStairs(10)", climbStairs(10), 89)

	// Task 3 — Max Subarray
	check("maxSubarray 1", maxSubarray([]int{-2, 1, -3, 4, -1, 2, 1, -5, 4}), 6)
	check("maxSubarray 2", maxSubarray([]int{1}), 1)
	check("maxSubarray all neg", maxSubarray([]int{-1, -2, -3}), -1)

	// Task 4 — Coin Change
	check("coinChange [1,5,11] 15", coinChange([]int{1, 5, 11}, 15), 3)
	check("coinChange [1,5,11] 11", coinChange([]int{1, 5, 11}, 11), 1)
	check("coinChange [2] 3", coinChange([]int{2}, 3), -1)
	check("coinChange [1,2,5] 11", coinChange([]int{1, 2, 5}, 11), 3)

	// Task 5 — House Robber
	check("houseRobber [1,2,3,1]", houseRobber([]int{1, 2, 3, 1}), 4)
	check("houseRobber [2,7,9,3,1]", houseRobber([]int{2, 7, 9, 3, 1}), 12)
	check("houseRobber [2,1,1,2]", houseRobber([]int{2, 1, 1, 2}), 4)

	// Task 6 — LIS
	check("LIS [10,9,2,5,3,7,101,18]", longestIncreasingSubsequence([]int{10, 9, 2, 5, 3, 7, 101, 18}), 4)
	check("LIS [0,1,0,3,2,3]", longestIncreasingSubsequence([]int{0, 1, 0, 3, 2, 3}), 4)
	check("LIS [7,7,7,7]", longestIncreasingSubsequence([]int{7, 7, 7, 7}), 1)

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 11 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
