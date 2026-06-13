// Week 9 Bonus — Trees (Go)
// ===========================
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"math"
	"strings"
)

// ===========================================================================
// TREE NODE
// ===========================================================================

type TreeNode struct {
	Value int
	Left  *TreeNode
	Right *TreeNode
}

// ===========================================================================
// TASK 1 — BST
// ===========================================================================

type BST struct {
	Root *TreeNode
}

func (bst *BST) Insert(value int) {
	bst.Root = insertNode(bst.Root, value)
}

func insertNode(node *TreeNode, value int) *TreeNode {
	// TODO: Recursive insert
	// If node == nil: return &TreeNode{Value: value}
	// If value < node.Value: node.Left = insertNode(node.Left, value)
	// If value > node.Value: node.Right = insertNode(node.Right, value)
	// Return node
	if node == nil {
		return &TreeNode{Value: value}
	}
	// TODO: finish this
	return node
}

func (bst *BST) Search(value int) bool {
	// TODO: Recursive or iterative search
	return false
}

func (bst *BST) Inorder() []int {
	result := []int{}
	inorder(bst.Root, &result)
	return result
}

func inorder(node *TreeNode, result *[]int) {
	// TODO: Left → visit → Right
}

func (bst *BST) LevelOrder() []int {
	if bst.Root == nil {
		return []int{}
	}
	result := []int{}
	queue := []*TreeNode{bst.Root}
	// TODO: BFS
	_ = queue
	return result
}

func (bst *BST) Height() int {
	return height(bst.Root)
}

func height(node *TreeNode) int {
	// TODO: max(height(left), height(right)) + 1, -1 for nil
	if node == nil {
		return -1
	}
	// TODO
	return 0
}

// ===========================================================================
// TASK 2 — Maximum Depth
// ===========================================================================

func maxDepth(root *TreeNode) int {
	// TODO: 0 for nil, 1 + max(left, right) otherwise
	return 0
}

// ===========================================================================
// TASK 3 — Validate BST
// ===========================================================================

func isValidBST(root *TreeNode) bool {
	return validateBST(root, math.MinInt64, math.MaxInt64)
}

func validateBST(node *TreeNode, minVal, maxVal int) bool {
	// TODO: Same approach as Python
	if node == nil {
		return true
	}
	// TODO
	return false
}

// ===========================================================================
// TASK 4 — Lowest Common Ancestor (BST)
// ===========================================================================

func lowestCommonAncestor(root *TreeNode, p, q int) int {
	// TODO: Use BST property to navigate
	if root == nil {
		return -1
	}
	// TODO
	return 0
}

// ===========================================================================
// TASK 5 — Level Order Level by Level
// ===========================================================================

func levelOrderLevels(root *TreeNode) [][]int {
	if root == nil {
		return [][]int{}
	}
	result := [][]int{}
	queue := []*TreeNode{root}
	// TODO: Process one level at a time
	// levelSize := len(queue)
	// for i := 0; i < levelSize; i++ { ... }
	_ = queue
	return result
}

// ===========================================================================
// HELPER — Build tree from slice (level order)
// ===========================================================================

func buildTree(values []interface{}) *TreeNode {
	if len(values) == 0 || values[0] == nil {
		return nil
	}
	root := &TreeNode{Value: values[0].(int)}
	queue := []*TreeNode{root}
	i := 1
	for len(queue) > 0 && i < len(values) {
		node := queue[0]
		queue = queue[1:]
		if i < len(values) && values[i] != nil {
			node.Left = &TreeNode{Value: values[i].(int)}
			queue = append(queue, node.Left)
		}
		i++
		if i < len(values) && values[i] != nil {
			node.Right = &TreeNode{Value: values[i].(int)}
			queue = append(queue, node.Right)
		}
		i++
	}
	return root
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

	// Task 1 — BST
	bst := &BST{}
	for _, v := range []int{10, 5, 15, 3, 7, 20} {
		bst.Insert(v)
	}
	check("BST: search 7", bst.Search(7), true)
	check("BST: search 99", bst.Search(99), false)
	check("BST: inorder", fmt.Sprintf("%v", bst.Inorder()), "[3 5 7 10 15 20]")
	check("BST: height", bst.Height(), 2)

	// Task 2 — Max Depth
	root1 := buildTree([]interface{}{3, 9, 20, nil, nil, 15, 7})
	check("maxDepth: 3 levels", maxDepth(root1), 3)
	check("maxDepth: nil", maxDepth(nil), 0)

	// Task 3 — Valid BST
	validRoot := buildTree([]interface{}{5, 3, 7, 2, 4, 6, 8})
	check("isValidBST: valid", isValidBST(validRoot), true)
	invalidRoot := buildTree([]interface{}{5, 1, 4, nil, nil, 3, 6})
	check("isValidBST: invalid", isValidBST(invalidRoot), false)

	// Task 4 — LCA
	bst2 := &BST{}
	for _, v := range []int{6, 2, 8, 0, 4, 7, 9, 3, 5} {
		bst2.Insert(v)
	}
	check("LCA(2,8)", lowestCommonAncestor(bst2.Root, 2, 8), 6)
	check("LCA(2,4)", lowestCommonAncestor(bst2.Root, 2, 4), 2)
	check("LCA(3,5)", lowestCommonAncestor(bst2.Root, 3, 5), 4)

	// Task 5 — Level Order Levels
	root3 := buildTree([]interface{}{3, 9, 20, nil, nil, 15, 7})
	levels := levelOrderLevels(root3)
	check("levelOrderLevels count", len(levels), 3)
	if len(levels) == 3 {
		check("levelOrderLevels[0]", fmt.Sprintf("%v", levels[0]), "[3]")
		check("levelOrderLevels[1]", fmt.Sprintf("%v", levels[1]), "[9 20]")
		check("levelOrderLevels[2]", fmt.Sprintf("%v", levels[2]), "[15 7]")
	}

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 9 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
