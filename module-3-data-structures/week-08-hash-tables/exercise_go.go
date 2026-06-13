// Week 8 Bonus — Hash Tables (Go)
// ==================================
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"sort"
	"strings"
)

// ===========================================================================
// TASK 1 — HashTable from scratch (chaining)
// ===========================================================================

type entry struct {
	key   string
	value interface{}
}

type HashTable struct {
	capacity int
	size     int
	buckets  [][]entry
}

func NewHashTable(capacity int) *HashTable {
	return &HashTable{
		capacity: capacity,
		size:     0,
		buckets:  make([][]entry, capacity),
	}
}

func (ht *HashTable) hash(key string) int {
	// Simple hash: sum of rune values mod capacity
	// In production you'd use a better function (FNV, etc.)
	h := 0
	for _, c := range key {
		h = (h*31 + int(c)) % ht.capacity
	}
	if h < 0 {
		h += ht.capacity
	}
	return h
}

func (ht *HashTable) Set(key string, value interface{}) {
	// TODO: Find bucket, search for existing key, update or append
	// If float64(ht.size)/float64(ht.capacity) > 0.75: call ht.resize()
}

func (ht *HashTable) Get(key string) (interface{}, bool) {
	// TODO: Hash key, search bucket, return value and true if found
	return nil, false
}

func (ht *HashTable) Delete(key string) bool {
	// TODO: Hash key, find and remove from bucket
	return false
}

func (ht *HashTable) Len() int {
	return ht.size
}

func (ht *HashTable) resize() {
	// TODO: Double capacity, rehash all entries
}

// ===========================================================================
// TASK 2 — Group Anagrams
// ===========================================================================

func groupAnagrams(strs []string) [][]string {
	// TODO: Same approach as Python
	// Key: sort the characters of each string → use as map key
	// In Go: split to []rune, sort, join back to string
	//
	// groups := map[string][]string{}
	// for _, s := range strs {
	//     runes := []rune(s)
	//     sort.Slice(runes, ...)
	//     key := string(runes)
	//     groups[key] = append(groups[key], s)
	// }
	return nil
}

// ===========================================================================
// TASK 3 — Longest Substring Without Repeating Characters
// ===========================================================================

func lengthOfLongestSubstring(s string) int {
	// TODO: Sliding window + map[rune]int (char → last seen index)
	return 0
}

// ===========================================================================
// TASK 4 — Subarray Sum Equals K
// ===========================================================================

func subarraySum(nums []int, k int) int {
	// TODO: Prefix sum + map[int]int
	// seen := map[int]int{0: 1}
	return 0
}

// ===========================================================================
// TASK 5 — Find All Pairs
// ===========================================================================

func findAllPairs(nums []int, target int) [][2]int {
	// TODO: Use a map/set to track seen values
	// Store result as [][2]int (sorted pairs)
	// Deduplicate using a set of [2]int
	return nil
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

	// Task 1 — HashTable
	ht := NewHashTable(8)
	ht.Set("name", "Alice")
	ht.Set("age", 20)
	v, ok := ht.Get("name")
	check("HT: get name", ok && v == "Alice", true)
	check("HT: len", ht.Len(), 2)
	ht.Set("name", "Bob")
	v, _ = ht.Get("name")
	check("HT: update", v, "Bob")
	check("HT: len after update", ht.Len(), 2)
	ht.Delete("age")
	_, ok = ht.Get("age")
	check("HT: delete", ok, false)

	// Task 2 — Group Anagrams
	result := groupAnagrams([]string{"eat", "tea", "tan", "ate", "nat", "bat"})
	// Sort groups for comparison
	for _, g := range result {
		sort.Strings(g)
	}
	sort.Slice(result, func(i, j int) bool {
		return strings.Join(result[i], "") < strings.Join(result[j], "")
	})
	check("groupAnagrams: count", len(result), 3)

	// Task 3 — Longest Substring
	check("longestSubstr abcabcbb", lengthOfLongestSubstring("abcabcbb"), 3)
	check("longestSubstr bbbbb", lengthOfLongestSubstring("bbbbb"), 1)
	check("longestSubstr pwwkew", lengthOfLongestSubstring("pwwkew"), 3)
	check("longestSubstr empty", lengthOfLongestSubstring(""), 0)

	// Task 4 — Subarray Sum
	check("subarraySum [1,1,1] k=2", subarraySum([]int{1, 1, 1}, 2), 2)
	check("subarraySum [1,2,3] k=3", subarraySum([]int{1, 2, 3}, 3), 2)

	// Task 5 — Find All Pairs
	pairs := findAllPairs([]int{1, 5, 3, 3, 2, 4}, 6)
	sort.Slice(pairs, func(i, j int) bool {
		return pairs[i][0] < pairs[j][0]
	})
	check("findAllPairs count", len(pairs), 3)
	if len(pairs) == 3 {
		check("findAllPairs[0]", pairs[0], [2]int{1, 5})
		check("findAllPairs[1]", pairs[1], [2]int{2, 4})
		check("findAllPairs[2]", pairs[2], [2]int{3, 3})
	}

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 8 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
