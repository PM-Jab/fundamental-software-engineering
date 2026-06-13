// Week 7 Bonus — Stacks & Queues (Go)
// ======================================
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"strconv"
	"strings"
)

// ===========================================================================
// TASK 1 — MinStack
// ===========================================================================

type MinStack struct {
	stack    []int
	minStack []int
}

func (ms *MinStack) Push(value int) {
	// TODO: Push to stack; push to minStack if minStack empty or value <= top of minStack
}

func (ms *MinStack) Pop() int {
	// TODO: Pop from stack; also pop from minStack if value == minStack top
	return 0
}

func (ms *MinStack) Peek() int {
	// TODO
	return 0
}

func (ms *MinStack) GetMin() int {
	// TODO: Return top of minStack
	return 0
}

func (ms *MinStack) IsEmpty() bool {
	return len(ms.stack) == 0
}

// ===========================================================================
// TASK 2 — Queue From Two Stacks
// ===========================================================================

type QueueFromStacks struct {
	inbox  []int
	outbox []int
}

func (q *QueueFromStacks) Enqueue(value int) {
	// TODO: Push to inbox
}

func (q *QueueFromStacks) Dequeue() (int, error) {
	// TODO: If outbox empty, transfer all from inbox to outbox
	// Then pop from outbox
	return 0, fmt.Errorf("queue is empty")
}

func (q *QueueFromStacks) Peek() (int, error) {
	// TODO: Same as Dequeue but don't remove
	return 0, fmt.Errorf("queue is empty")
}

func (q *QueueFromStacks) IsEmpty() bool {
	return len(q.inbox) == 0 && len(q.outbox) == 0
}

// ===========================================================================
// TASK 3 — Valid Parentheses
// ===========================================================================

func isValidParentheses(s string) bool {
	stack := []rune{}
	matching := map[rune]rune{
		')': '(',
		'}': '{',
		']': '[',
	}

	// TODO: Same algorithm as Python version
	// Use stack of runes
	_ = stack
	_ = matching
	return false
}

// ===========================================================================
// TASK 4 — Daily Temperatures
// ===========================================================================

func dailyTemperatures(temperatures []int) []int {
	n := len(temperatures)
	result := make([]int, n)
	stack := []int{} // stores indices

	// TODO: Monotonic stack approach
	_ = stack
	return result
}

// ===========================================================================
// TASK 5 — Evaluate RPN
// ===========================================================================

func evalRPN(tokens []string) int {
	stack := []int{}

	// TODO: Push numbers, apply operators
	// For integer division in Go: a / b truncates toward zero automatically
	// Use strconv.Atoi(token) to parse numbers

	_ = stack
	_ = strconv.Atoi
	return 0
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

	// Task 1 — MinStack
	ms := &MinStack{}
	ms.Push(5)
	ms.Push(3)
	ms.Push(7)
	ms.Push(2)
	check("MinStack: get_min after 4 pushes", ms.GetMin(), 2)
	check("MinStack: peek", ms.Peek(), 2)
	ms.Pop()
	check("MinStack: get_min after pop 2", ms.GetMin(), 3)
	ms.Pop()
	check("MinStack: get_min after pop 7", ms.GetMin(), 3)

	// Task 2 — QueueFromStacks
	q := &QueueFromStacks{}
	q.Enqueue(1)
	q.Enqueue(2)
	q.Enqueue(3)
	v, _ := q.Dequeue()
	check("Queue: dequeue 1st", v, 1)
	v, _ = q.Dequeue()
	check("Queue: dequeue 2nd", v, 2)
	q.Enqueue(4)
	v, _ = q.Dequeue()
	check("Queue: dequeue 3rd", v, 3)
	v, _ = q.Dequeue()
	check("Queue: dequeue 4th", v, 4)
	check("Queue: empty", q.IsEmpty(), true)

	// Task 3 — Valid Parentheses
	check("parens: ()", isValidParentheses("()"), true)
	check("parens: ()[]{}", isValidParentheses("()[]{}"), true)
	check("parens: (]", isValidParentheses("(]"), false)
	check("parens: ([)]", isValidParentheses("([)]"), false)
	check("parens: {[]}", isValidParentheses("{[]}"), true)

	// Task 4 — Daily Temperatures
	check("dailyTemps 1",
		fmt.Sprintf("%v", dailyTemperatures([]int{73, 74, 75, 71, 69, 72, 76, 73})),
		"[1 1 4 2 1 1 0 0]")
	check("dailyTemps 2",
		fmt.Sprintf("%v", dailyTemperatures([]int{30, 40, 50, 60})),
		"[1 1 1 0]")

	// Task 5 — RPN
	check("RPN: (2+1)*3", evalRPN([]string{"2", "1", "+", "3", "*"}), 9)
	check("RPN: 4+(13/5)", evalRPN([]string{"4", "13", "5", "/", "+"}), 6)

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 7 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
