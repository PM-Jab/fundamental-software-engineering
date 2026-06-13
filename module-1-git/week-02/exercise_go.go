// Week 2 Bonus Exercise — Branching & Collaboration (Go)
// ========================================================
// Same tasks as exercise_python.py, in Go.
//
// Run with:  go run exercise_go.go

package main

import (
	"fmt"
	"sort"
	"strings"
	"unicode"
)

// ===========================================================================
// TASK 1 — Branch Name Validator
// ===========================================================================

func isValidBranchName(name string) bool {
	validPrefixes := []string{"feature/", "fix/", "chore/", "hotfix/"}

	// TODO: Implement the same rules as Python version:
	// - Not empty
	// - Must start with one of validPrefixes
	// - No spaces
	// - No uppercase letters
	// - Minimum length of 10 characters total
	//
	// Hints:
	//   strings.HasPrefix(name, prefix)
	//   strings.Contains(name, " ")
	//   for _, r := range name { unicode.IsUpper(r) }
	//   len(name) >= 10

	_ = validPrefixes
	_ = unicode.IsUpper // hint
	return false
}

// ===========================================================================
// TASK 2 — Conflict Detector
// ===========================================================================

func hasMergeConflict(fileContent string) bool {
	// TODO: Check for all three conflict markers
	// strings.Contains() is your friend
	return false
}

// ===========================================================================
// TASK 3 — Pull Request Description Generator
// ===========================================================================

func generatePRDescription(title, what, why, testing string) string {
	// TODO: Build the formatted PR description string
	// Use fmt.Sprintf or strings.Builder
	// Format:
	//   # <title>
	//
	//   ## What does this PR do?
	//   <what>
	//
	//   ## Why?
	//   <why>
	//
	//   ## Testing
	//   <testing>
	return ""
}

// ===========================================================================
// TASK 4 — Git Log Analyzer
// ===========================================================================

type BranchAnalysis struct {
	BranchCount        int
	LargestBranch      string
	SharedCommits      []string // sorted A-Z
	TotalUniqueCommits int
}

func analyzeBranches(branchCommits map[string][]string) BranchAnalysis {
	// TODO: Implement branch analysis
	//
	// For SharedCommits:
	//   - Start with the commits of the first branch
	//   - Intersect with every other branch's commits
	//   - In Go, use map[string]bool as a set
	//
	// For TotalUniqueCommits:
	//   - Collect all commits in a set, count unique ones
	//
	// For LargestBranch:
	//   - Find branch with max len(commits)
	//   - Tie-break alphabetically

	_ = sort.Strings // hint: use this to sort SharedCommits
	return BranchAnalysis{}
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

	// Task 1
	check("Task 1: valid feature branch", isValidBranchName("feature/add-search"), true)
	check("Task 1: valid fix branch", isValidBranchName("fix/login-bug"), true)
	check("Task 1: no prefix", isValidBranchName("main"), false)
	check("Task 1: uppercase", isValidBranchName("Feature/add-search"), false)
	check("Task 1: too short", isValidBranchName("feature/x"), false)
	check("Task 1: has space", isValidBranchName("feature/add search"), false)

	// Task 2
	clean := "x = 1\ny = 2\nz = 3"
	conflicted := "<<<<<<< HEAD\nx = 1\n=======\nx = 2\n>>>>>>> feature/test"
	check("Task 2: clean file", hasMergeConflict(clean), false)
	check("Task 2: conflicted file", hasMergeConflict(conflicted), true)

	// Task 3
	desc := generatePRDescription("Add search", "Adds search bar", "Users need it", "Manual testing done")
	check("Task 3: has title", strings.Contains(desc, "# Add search"), true)
	check("Task 3: has what section", strings.Contains(desc, "## What does this PR do?"), true)
	check("Task 3: has why section", strings.Contains(desc, "## Why?"), true)
	check("Task 3: has testing section", strings.Contains(desc, "## Testing"), true)

	// Task 4
	branchCommits := map[string][]string{
		"main":      {"a1", "b2", "c3"},
		"feature/x": {"a1", "b2", "d4", "e5"},
		"fix/y":     {"a1", "f6"},
	}
	result := analyzeBranches(branchCommits)
	check("Task 4: branch count", result.BranchCount, 3)
	check("Task 4: largest branch", result.LargestBranch, "feature/x")
	check("Task 4: shared commits", fmt.Sprintf("%v", result.SharedCommits), "[a1]")
	check("Task 4: total unique commits", result.TotalUniqueCommits, 6)

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 2 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
