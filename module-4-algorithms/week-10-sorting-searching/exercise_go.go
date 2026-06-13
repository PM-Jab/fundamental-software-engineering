// Week 10 Bonus — Sorting & Searching (Go)
// ==========================================
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"math/rand"
	"sort"
	"strings"
	"time"
)

// ===========================================================================
// TASK 1 — Sorting Algorithms
// ===========================================================================

func bubbleSort(arr []int) []int {
	a := make([]int, len(arr))
	copy(a, arr)
	n := len(a)
	for i := 0; i < n; i++ {
		swapped := false
		for j := 0; j < n-i-1; j++ {
			// TODO: swap if out of order, set swapped = true
			_ = swapped
		}
		// TODO: if !swapped: break
	}
	return a
}

func selectionSort(arr []int) []int {
	a := make([]int, len(arr))
	copy(a, arr)
	// TODO: Find min in a[i:], swap to position i
	return a
}

func insertionSort(arr []int) []int {
	a := make([]int, len(arr))
	copy(a, arr)
	// TODO: For each i from 1 to n-1, insert a[i] into correct position
	return a
}

func mergeSort(arr []int) []int {
	if len(arr) <= 1 {
		return arr
	}
	// TODO: Split, recurse, merge
	return arr
}

func mergeSorted(left, right []int) []int {
	// TODO: Two-pointer merge of two sorted slices
	return nil
}

func quickSort(arr []int) []int {
	a := make([]int, len(arr))
	copy(a, arr)
	quickSortHelper(a, 0, len(a)-1)
	return a
}

func quickSortHelper(arr []int, low, high int) {
	if low < high {
		// TODO: pivotIdx := partition(arr, low, high)
		// quickSortHelper(arr, low, pivotIdx-1)
		// quickSortHelper(arr, pivotIdx+1, high)
	}
}

func partition(arr []int, low, high int) int {
	// TODO: Lomuto partition
	return 0
}

// ===========================================================================
// TASK 2 — Binary Search
// ===========================================================================

func binarySearch(arr []int, target int) int {
	// TODO
	return -1
}

func binarySearchLeftmost(arr []int, target int) int {
	// TODO: Find leftmost occurrence
	return -1
}

func binarySearchRightmost(arr []int, target int) int {
	// TODO: Find rightmost occurrence
	return -1
}

// ===========================================================================
// TASK 3 — Search in Rotated Sorted Array
// ===========================================================================

func searchRotated(nums []int, target int) int {
	// TODO: Determine which half is sorted, search appropriately
	return -1
}

// ===========================================================================
// TASK 4 — Benchmark
// ===========================================================================

func benchmark(n int) {
	arr := make([]int, n)
	for i := range arr {
		arr[i] = rand.Intn(n * 10)
	}

	type sorter struct {
		name string
		fn   func([]int) []int
	}

	sorters := []sorter{
		{"Bubble Sort", bubbleSort},
		{"Selection Sort", selectionSort},
		{"Insertion Sort", insertionSort},
		{"Merge Sort", mergeSort},
		{"Quicksort", quickSort},
		{"Go sort.Ints", func(a []int) []int {
			b := make([]int, len(a))
			copy(b, a)
			sort.Ints(b)
			return b
		}},
	}

	fmt.Printf("\nBenchmark: sorting %d random integers\n", n)
	fmt.Println(strings.Repeat("-", 45))

	expected := make([]int, len(arr))
	copy(expected, arr)
	sort.Ints(expected)

	for _, s := range sorters {
		start := time.Now()
		result := s.fn(arr)
		elapsed := time.Since(start)
		// Verify correctness
		correct := fmt.Sprintf("%v", result) == fmt.Sprintf("%v", expected)
		if correct {
			fmt.Printf("%-30s %v\n", s.name, elapsed)
		} else {
			fmt.Printf("%-30s INCORRECT OUTPUT\n", s.name)
		}
	}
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

	testCases := [][]int{
		{64, 34, 25, 12, 22, 11, 90},
		{1},
		{},
		{3, 1, 4, 1, 5, 9, 2, 6},
		{5, 4, 3, 2, 1},
		{1, 2, 3, 4, 5},
	}

	type sorter struct {
		name string
		fn   func([]int) []int
	}

	sorters := []sorter{
		{"bubbleSort", bubbleSort},
		{"selectionSort", selectionSort},
		{"insertionSort", insertionSort},
		{"mergeSort", mergeSort},
		{"quickSort", quickSort},
	}

	for _, s := range sorters {
		ok := true
		for _, tc := range testCases {
			result := s.fn(tc)
			expected := make([]int, len(tc))
			copy(expected, tc)
			sort.Ints(expected)
			if fmt.Sprintf("%v", result) != fmt.Sprintf("%v", expected) {
				ok = false
				break
			}
		}
		check(s.name, ok, true)
	}

	// Binary search
	sorted := []int{1, 3, 5, 7, 9, 11, 13, 15}
	check("binarySearch: found", binarySearch(sorted, 7), 3)
	check("binarySearch: not found", binarySearch(sorted, 4), -1)
	check("binarySearch: empty", binarySearch([]int{}, 1), -1)

	withDups := []int{1, 2, 2, 2, 3, 4}
	check("binarySearchLeftmost", binarySearchLeftmost(withDups, 2), 1)
	check("binarySearchRightmost", binarySearchRightmost(withDups, 2), 3)

	// Rotated search
	check("searchRotated: found", searchRotated([]int{4, 5, 6, 7, 0, 1, 2}, 0), 4)
	check("searchRotated: not found", searchRotated([]int{4, 5, 6, 7, 0, 1, 2}, 3), -1)
	check("searchRotated: single", searchRotated([]int{1}, 0), -1)

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)

	benchmark(5000)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 10 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
