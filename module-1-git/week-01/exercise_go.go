// Week 1 Bonus Exercise — Git Fundamentals (Go)
// ================================================
// Same tasks as exercise_python.py, written in Go.
// Work through these with your brother.
//
// Run with:  go run exercise_go.go
// Test with: go test (if you split into _test.go)

package main

import (
	"fmt"
	"sort"
	"strings"
)

// ===========================================================================
// TASK 1 — Personal Info
// ===========================================================================

type PersonalInfo struct {
	Name  string
	Year  int
	Major string
	Goal  string
}

func getPersonalInfo() PersonalInfo {
	// TODO: Return a PersonalInfo struct with your information
	return PersonalInfo{}
}

// ===========================================================================
// TASK 2 — Commit Message Validator
// ===========================================================================

func isGoodCommitMessage(message string) bool {
	// Bad messages to reject
	badMessages := map[string]bool{
		"fix": true, "stuff": true, "update": true,
		"changes": true, "wip": true, "asdf": true,
	}

	// TODO: Implement the same rules as the Python version:
	// - Not empty
	// - At least 10 characters
	// - Does not start with a lowercase letter
	// - Not in badMessages
	// - 72 characters or fewer
	//
	// Hint: strings.ToLower(), len(), unicode.IsUpper()
	// For checking first character: rune(message[0])

	_ = badMessages // remove this line when you start implementing
	return false
}

// ===========================================================================
// TASK 3 — .gitignore Generator
// ===========================================================================

func generateGitignore(language string) string {
	rules := map[string][]string{
		"python": {
			"# Python",
			"__pycache__/",
			"*.py[cod]",
			"*.pyc",
			".env",
			"venv/",
			".venv/",
			"*.egg-info/",
			"dist/",
			"build/",
			".DS_Store",
		},
		"go": {
			"# Go",
			"*.exe",
			"*.exe~",
			"*.dll",
			"*.so",
			"*.dylib",
			"*.test",
			"*.out",
			"/vendor/",
			"/bin/",
			".env",
			".DS_Store",
		},
		"node": {
			"# Node",
			"node_modules/",
			"*.log",
			"npm-debug.log*",
			".env",
			"dist/",
			"build/",
			".DS_Store",
		},
	}

	// TODO: Look up language in rules map
	// If found, return strings.Join(lines, "\n")
	// If not found, return ""

	_ = rules // remove this line when you start implementing
	return ""
}

// ===========================================================================
// TASK 4 — Commit Log Formatter
// ===========================================================================

type Commit struct {
	Hash    string
	Message string
	Author  string
}

func formatCommitLog(commits []Commit) string {
	// TODO: Format each commit as "<hash>  <message>  (<author>)"
	// Join all lines with "\n"
	// Hint: use a strings.Builder or a slice + strings.Join
	return ""
}

// ===========================================================================
// TASK 5 — Git Stats
// ===========================================================================

type GitStats struct {
	TotalCommits int
	Authors      []string // sorted A-Z, no duplicates
	MostActive   string
}

func gitStats(commits []Commit) GitStats {
	// TODO: Implement git stats
	// - Count total commits
	// - Collect unique authors, sorted A-Z
	// - Find the author with the most commits
	//   (tie-break: first alphabetically)
	//
	// Hint: use a map[string]int to count per author
	// Then use sort.Strings() to sort the authors slice
	_ = sort.Strings // hint: you'll need this

	return GitStats{}
}

// ===========================================================================
// TESTS
// ===========================================================================

func runTests() {
	passed := 0
	failed := 0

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
	info := getPersonalInfo()
	check("Task 1: PersonalInfo.Year", info.Year > 0, true)
	check("Task 1: PersonalInfo.Name not empty", info.Name != "", true)

	// Task 2
	check("Task 2: good message", isGoodCommitMessage("Add login validation"), true)
	check("Task 2: bad message 'fix'", isGoodCommitMessage("fix"), false)
	check("Task 2: empty message", isGoodCommitMessage(""), false)
	check("Task 2: lowercase start", isGoodCommitMessage("fixed the bug"), false)
	check("Task 2: too long", isGoodCommitMessage(strings.Repeat("A", 73)), false)

	// Task 3
	pyIgnore := generateGitignore("python")
	check("Task 3: python __pycache__", strings.Contains(pyIgnore, "__pycache__/"), true)
	check("Task 3: python *.pyc", strings.Contains(pyIgnore, "*.pyc"), true)
	goIgnore := generateGitignore("go")
	check("Task 3: go *.exe", strings.Contains(goIgnore, "*.exe"), true)
	check("Task 3: unknown language", generateGitignore("java"), "")

	// Task 4
	commits := []Commit{
		{Hash: "a1b2c3d", Message: "Add login page", Author: "Alice"},
		{Hash: "e4f5g6h", Message: "Fix typo", Author: "Bob"},
	}
	log := formatCommitLog(commits)
	check("Task 4: contains hash", strings.Contains(log, "a1b2c3d"), true)
	check("Task 4: contains author", strings.Contains(log, "Alice"), true)
	check("Task 4: contains message", strings.Contains(log, "Add login page"), true)

	// Task 5
	commits2 := []Commit{
		{Hash: "a1b2c3d", Message: "Init", Author: "Alice"},
		{Hash: "e4f5g6h", Message: "Add feature", Author: "Bob"},
		{Hash: "i7j8k9l", Message: "Fix bug", Author: "Alice"},
	}
	stats := gitStats(commits2)
	check("Task 5: total commits", stats.TotalCommits, 3)
	check("Task 5: authors", fmt.Sprintf("%v", stats.Authors), "[Alice Bob]")
	check("Task 5: most active", stats.MostActive, "Alice")

	fmt.Printf("\n%d passed, %d failed\n", passed, failed)
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("Running Week 1 Go Tests")
	fmt.Println(strings.Repeat("=", 50))
	runTests()
}
