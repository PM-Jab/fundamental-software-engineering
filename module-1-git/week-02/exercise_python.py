"""
Week 2 Exercise — Branching & Collaboration
=============================================
This exercise has TWO parts:

PART A — Git Workflow Practice (do this in your terminal, not in code)
PART B — Python Code (complete the functions below)

===== PART A: GIT WORKFLOW =====

Follow these steps exactly. This is the most important part of Week 2.

STEP 1: Make sure you're on main and it's clean
  git checkout main
  git status   (should say "nothing to commit")

STEP 2: Create a feature branch for this week's work
  git checkout -b feature/week2-branching

STEP 3: Complete the Python tasks below (Part B), committing after each task.

STEP 4: Simulate a merge conflict
  a) Create a second branch from main:
       git checkout main
       git checkout -b feature/conflict-test

  b) Edit the CONFLICT_ZONE variable below (change the value to anything)
       git add exercise_python.py
       git commit -m "Change conflict zone on conflict-test branch"

  c) Go back to your feature branch:
       git checkout feature/week2-branching

  d) Edit the CONFLICT_ZONE variable to something DIFFERENT
       git add exercise_python.py
       git commit -m "Change conflict zone on week2 branch"

  e) Merge conflict-test into your feature branch:
       git merge feature/conflict-test

  f) Git will report a conflict. Open the file, resolve it, then:
       git add exercise_python.py
       git commit -m "Resolve merge conflict in CONFLICT_ZONE"

STEP 5: Push your feature branch to GitHub
  git push origin feature/week2-branching

STEP 6: Go to GitHub, open a Pull Request from feature/week2-branching → main
  Write a proper PR description explaining what you changed.

===== PART B: PYTHON CODE =====
Complete the functions below. Commit after each task.
"""

# This variable is used for the merge conflict simulation in Part A Step 4.
# Do NOT change it now — only change it as part of the conflict exercise.
CONFLICT_ZONE = "original value"


# ===========================================================================
# TASK 1 — Branch Name Validator
# ===========================================================================
# Commit: "Week 2: Add branch name validator"

def is_valid_branch_name(name: str) -> bool:
    """
    Returns True if the branch name follows good conventions.

    Rules:
    - Not empty
    - Must start with one of: "feature/", "fix/", "chore/", "hotfix/"
    - No spaces allowed
    - No uppercase letters allowed
    - Minimum length of 10 characters total (including the prefix)

    Examples:
        is_valid_branch_name("feature/add-search")   -> True
        is_valid_branch_name("fix/login-bug")        -> True
        is_valid_branch_name("main")                 -> False (no prefix)
        is_valid_branch_name("Feature/add-search")   -> False (uppercase)
        is_valid_branch_name("feature/x")            -> False (too short)
        is_valid_branch_name("feature/add search")   -> False (space)
    """
    VALID_PREFIXES = ["feature/", "fix/", "chore/", "hotfix/"]

    # TODO: Implement branch name validation
    pass


# ===========================================================================
# TASK 2 — Conflict Detector
# ===========================================================================
# Commit: "Week 2: Add merge conflict detector"

def has_merge_conflict(file_content: str) -> bool:
    """
    Returns True if the file content contains unresolved merge conflict markers.

    Merge conflict markers look like:
        <<<<<<< HEAD
        some code
        =======
        other code
        >>>>>>> branch-name

    Args:
        file_content: The full text content of a file

    Returns:
        True if conflict markers are present, False otherwise

    Examples:
        has_merge_conflict("x = 1\ny = 2") -> False
        has_merge_conflict("<<<<<<< HEAD\nx=1\n=======\nx=2\n>>>>>>> feature") -> True
    """
    # TODO: Check for the presence of all three conflict markers
    # Hint: use the 'in' operator to check for substrings
    pass


# ===========================================================================
# TASK 3 — Pull Request Description Generator
# ===========================================================================
# Commit: "Week 2: Add PR description generator"

def generate_pr_description(title: str, what: str, why: str, testing: str) -> str:
    """
    Generates a formatted Pull Request description string.

    Args:
        title:   The PR title
        what:    What this PR does
        why:     Why this change is needed
        testing: How it was tested

    Returns:
        A formatted string with Markdown headers:

        # <title>

        ## What does this PR do?
        <what>

        ## Why?
        <why>

        ## Testing
        <testing>

    Example:
        generate_pr_description(
            title="Add search feature",
            what="Adds a search bar that filters items in real time",
            why="Users couldn't find content easily",
            testing="Manually tested with 50+ items"
        )
        Returns:
        "# Add search feature\n\n## What does this PR do?\nAdds a search..."
    """
    # TODO: Build and return the formatted string
    pass


# ===========================================================================
# TASK 4 — Git Log Analyzer
# ===========================================================================
# Commit: "Week 2: Add git log branch analyzer"

def analyze_branches(branch_commits: dict[str, list[str]]) -> dict:
    """
    Analyzes a simulated git branch structure.

    Args:
        branch_commits: A dict where keys are branch names and values are
                        lists of commit hashes on that branch.

    Returns:
        A dict with:
        - "branch_count": int — number of branches
        - "largest_branch": str — branch name with most commits
        - "shared_commits": list[str] — commits that appear in ALL branches,
                            sorted alphabetically
        - "total_unique_commits": int — count of all unique commit hashes
                                        across all branches

    Example:
        branch_commits = {
            "main": ["a1", "b2", "c3"],
            "feature/x": ["a1", "b2", "d4", "e5"],
            "fix/y": ["a1", "f6"],
        }
        Returns:
        {
            "branch_count": 3,
            "largest_branch": "feature/x",
            "shared_commits": ["a1"],      # only "a1" is in ALL 3 branches
            "total_unique_commits": 6      # a1, b2, c3, d4, e5, f6
        }
    """
    # TODO: Implement branch analysis
    # Hint: Use set intersection for shared_commits
    pass


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 2 Tests")
    print("=" * 50)

    # Task 1
    assert is_valid_branch_name("feature/add-search") == True
    assert is_valid_branch_name("fix/login-bug") == True
    assert is_valid_branch_name("main") == False
    assert is_valid_branch_name("Feature/add-search") == False
    assert is_valid_branch_name("feature/x") == False
    assert is_valid_branch_name("feature/add search") == False
    print("✓ Task 1: is_valid_branch_name()")

    # Task 2
    clean = "x = 1\ny = 2\nz = 3"
    conflicted = "<<<<<<< HEAD\nx = 1\n=======\nx = 2\n>>>>>>> feature/test"
    assert has_merge_conflict(clean) == False
    assert has_merge_conflict(conflicted) == True
    print("✓ Task 2: has_merge_conflict()")

    # Task 3
    desc = generate_pr_description(
        title="Add search",
        what="Adds search bar",
        why="Users need it",
        testing="Manual testing done"
    )
    assert "# Add search" in desc
    assert "## What does this PR do?" in desc
    assert "## Why?" in desc
    assert "## Testing" in desc
    assert "Adds search bar" in desc
    print("✓ Task 3: generate_pr_description()")

    # Task 4
    branch_commits = {
        "main": ["a1", "b2", "c3"],
        "feature/x": ["a1", "b2", "d4", "e5"],
        "fix/y": ["a1", "f6"],
    }
    result = analyze_branches(branch_commits)
    assert result["branch_count"] == 3
    assert result["largest_branch"] == "feature/x"
    assert result["shared_commits"] == ["a1"]
    assert result["total_unique_commits"] == 6
    print("✓ Task 4: analyze_branches()")

    print()
    print("All tests passed! 🎉")
    print()
    print("REMINDER: Did you complete Part A (the Git workflow)?")
    print("  - Created feature branch?")
    print("  - Simulated and resolved a merge conflict?")
    print("  - Opened a Pull Request on GitHub?")


if __name__ == "__main__":
    run_tests()
