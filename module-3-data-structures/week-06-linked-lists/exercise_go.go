// Week 6 Bonus — Linked Lists (Go)
// ===================================
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"strings"
)

// ===========================================================================
// NODE & LINKED LIST
// ===========================================================================

type Node struct {
	Value int
	Next  *Node
}

type LinkedList struct {
	Head *Node
	Size int
}

func (ll *LinkedList) Append(value int) {
	newNode := &Node{Value: value}
	if ll.Head == nil {
		ll.Head = newNode
	} else {
		// TODO: Traverse to last node and set its Next
	}
	ll.Size++
}

func (ll *LinkedList) Prepend(value int) {
	// TODO: Create new node, point to current head, update head
	ll.Size++
}

func (ll *LinkedList) Delete(value int) bool {
	// TODO: Handle empty list, head deletion, and middle deletion
	return false
}

func (ll *LinkedList) ToSlice() []int {
	result := []int{}
	current := ll.Head
	for current != nil {
		result = append(result, current.Value)
		current = current.Next
	}
	return result
}

// ===========================================================================
// TASK 1 — Reverse a Linked List
// ===========================================================================

func reverseList(head *Node) *Node {
	// TODO: Three-pointer technique
	// prev := (*Node)(nil), current := head
	return nil
}

// ===========================================================================
// TASK 2 — Find Middle Node
// ===========================================================================

func findMiddle(head *Node) *Node {
	// TODO: Slow/fast pointer
	return nil
}

// ===========================================================================
// TASK 3 — Detect Cycle
// ===========================================================================

func hasCycle(head *Node) bool {
	// TODO: Floyd's algorithm — slow moves 1, fast moves 2
	return false
}

// ===========================================================================
// TASK 4 — Remove Nth from End
// ===========================================================================

func removeNthFromEnd(head *Node, n int) *Node {
	// TODO: Two-pointer technique, one pass
	// Use a dummy node to simplify edge cases:
	//   dummy := &Node{Next: head}
	return nil
}

// ===========================================================================
// TASK 5 — Merge Two Sorted Lists
// ===========================================================================

func mergeSortedLists(l1, l2 *Node) *Node {
	// TODO: Use a dummy head
	// Compare values, attach smaller, advance that pointer
	return nil
}

// ===========================================================================
// HELPERS
// ===========================================================================

func buildList(values []int) *Node {
	if len(values) == 0 {
		return nil
	}
	head := &Node{Value: values[0]}
	current := head
	for _, v := range values[1:] {
		current.Next = &Node{Value: v}
		current = current.Next
	}
	return head
}

func listToSlice(head *Node) []int {
	result := []int{}
	current := head
	for current != nil {
		result = append(result, current.Value)
		current = current.Next
	}
	return result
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

	// LinkedList class
	ll := &LinkedList{}
	ll.Append(1)
	ll.Append(2)
	ll.Append(3)
	ll.Prepend(0)
	check("LL: append+prepend", fmt.Sprintf("%v", ll.ToSlice()), "[0 1 2 3]")
	check("LL: size", ll.Size, 4)
	ll.Delete(2)
	check("LL: delete middle", fmt.Sprintf("%v", ll.ToSlice()), "[0 1 3]")
	ll.Delete(0)
	check("LL: delete head", fmt.Sprintf("%v", ll.ToSlice()), "[1 3]")

	// Task 1 — Reverse
	h := buildList([]int{1, 2, 3, 4, 5})
	newH := reverseList(h)
	check("reverseList", fmt.Sprintf("%v", listToSlice(newH)), "[5 4 3 2 1]")

	// Task 2 — Middle
	h2 := buildList([]int{1, 2, 3})
	m := findMiddle(h2)
	check("findMiddle odd", m != nil && m.Value == 2, true)
	h3 := buildList([]int{1, 2, 3, 4})
	m2 := findMiddle(h3)
	check("findMiddle even (second middle)", m2 != nil && m2.Value == 3, true)

	// Task 3 — Cycle
	h4 := buildList([]int{1, 2, 3, 4})
	check("hasCycle: no cycle", hasCycle(h4), false)
	h5 := buildList([]int{1, 2, 3, 4})
	n2 := h5.Next
	n4 := h5.Next.Next.Next
	n4.Next = n2 // create cycle
	check("hasCycle: with cycle", hasCycle(h5), true)

	// Task 4 — Remove nth from end
	h6 := buildList([]int{1, 2, 3, 4, 5})
	newH6 := removeNthFromEnd(h6, 2)
	check("removeNthFromEnd", fmt.Sprintf("%v", listToSlice(newH6)), "[1 2 3 5]")

	// Task 5 — Merge sorted
	l1 := buildList([]int{1, 2, 4})
	l2 := buildList([]int{1, 3, 4})
	merged := mergeSortedLists(l1, l2)
	check("mergeSortedLists", fmt.Sprintf("%v", listToSlice(merged)), "[1 1 2 3 4 4]")

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 6 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
