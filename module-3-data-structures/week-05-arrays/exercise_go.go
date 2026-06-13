// Week 5 Bonus — Arrays & Strings (Go)
// =======================================
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"strings"
)

// ===========================================================================
// TASK 1 — DynamicArray (Generic Slice Wrapper)
// ===========================================================================
// Build a DynamicArray that wraps Go's built-in append mechanics
// but exposes Insert and Delete explicitly.

type DynamicArray[T any] struct {
	data []T
}

func NewDynamicArray[T any]() *DynamicArray[T] {
	return &DynamicArray[T]{data: make([]T, 0, 2)}
}

func (da *DynamicArray[T]) Len() int {
	return len(da.data)
}

func (da *DynamicArray[T]) Get(index int) (T, error) {
	// TODO: Support negative indexing (index < 0 → index + da.Len())
	// Return error if out of bounds
	var zero T
	return zero, fmt.Errorf("TODO: implement Get")
}

func (da *DynamicArray[T]) Append(value T) {
	// TODO: Use Go's built-in append
	// da.data = append(da.data, value)
}

func (da *DynamicArray[T]) Insert(index int, value T) error {
	// TODO: Bounds check (0 <= index <= da.Len())
	// Grow slice by one, shift elements right, insert
	//
	// Hint:
	//   da.data = append(da.data, zero)
	//   copy(da.data[index+1:], da.data[index:])
	//   da.data[index] = value
	return fmt.Errorf("TODO: implement Insert")
}

func (da *DynamicArray[T]) Delete(index int) (T, error) {
	// TODO: Bounds check
	// Save value, shift left, truncate slice
	//
	// Hint:
	//   val := da.data[index]
	//   copy(da.data[index:], da.data[index+1:])
	//   da.data = da.data[:da.Len()-1]
	var zero T
	return zero, fmt.Errorf("TODO: implement Delete")
}

// ===========================================================================
// TASK 2 — Two Sum
// ===========================================================================

func twoSum(nums []int, target int) []int {
	// TODO: Same O(n) approach as Python — use a map[int]int
	// map stores: value → index
	return nil
}

// ===========================================================================
// TASK 3 — Move Zeros
// ===========================================================================

func moveZeros(nums []int) {
	// TODO: Two-pointer technique, modify in place
}

// ===========================================================================
// TASK 4 — Longest Consecutive Sequence
// ===========================================================================

func longestConsecutive(nums []int) int {
	// TODO: Use a map[int]bool as a set
	// Only start counting at sequence beginnings (num-1 not in set)
	return 0
}

// ===========================================================================
// TASK 5 — Rotate Array
// ===========================================================================

func rotate(nums []int, k int) {
	// TODO: Three-reversal trick
	// Helper: reverse(nums, start, end int)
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

	// Task 1 — DynamicArray
	da := NewDynamicArray[int]()
	check("DA: initial length", da.Len(), 0)
	da.Append(10)
	da.Append(20)
	da.Append(30)
	check("DA: length after 3 appends", da.Len(), 3)
	v, err := da.Get(0)
	check("DA: get index 0", err == nil && v == 10, true)
	v, err = da.Get(-1)
	check("DA: get index -1", err == nil && v == 30, true)
	da.Insert(1, 15)
	v, _ = da.Get(1)
	check("DA: insert at 1", v, 15)
	removed, _ := da.Delete(0)
	check("DA: delete index 0", removed, 10)
	v, _ = da.Get(0)
	check("DA: after delete, index 0", v, 15)

	// Task 2 — Two Sum
	check("twoSum [2,7,11,15] 9", fmt.Sprintf("%v", twoSum([]int{2, 7, 11, 15}, 9)), "[0 1]")
	check("twoSum [3,2,4] 6", fmt.Sprintf("%v", twoSum([]int{3, 2, 4}, 6)), "[1 2]")

	// Task 3 — Move Zeros
	nums1 := []int{0, 1, 0, 3, 12}
	moveZeros(nums1)
	check("moveZeros", fmt.Sprintf("%v", nums1), "[1 3 12 0 0]")

	// Task 4 — Longest Consecutive
	check("longestConsecutive 1", longestConsecutive([]int{100, 4, 200, 1, 3, 2}), 4)
	check("longestConsecutive 2", longestConsecutive([]int{0, 3, 7, 2, 5, 8, 4, 6, 0, 1}), 9)

	// Task 5 — Rotate
	nums2 := []int{1, 2, 3, 4, 5, 6, 7}
	rotate(nums2, 3)
	check("rotate k=3", fmt.Sprintf("%v", nums2), "[5 6 7 1 2 3 4]")

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 5 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
