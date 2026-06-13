"""
Week 1 Exercise — Git Fundamentals
====================================
This file is both a Python exercise AND a Git exercise.
You'll write Python code and practice committing your work properly.

INSTRUCTIONS:
  Complete each TODO section below.
  After completing EACH numbered task, stage and commit your work:

    git add exercise_python.py
    git commit -m "Week 1: Complete task <N> - <short description>"

  By the end, your git log should show at least 5 separate commits.

Run this file with:  python exercise_python.py
"""


# ===========================================================================
# TASK 1 — Personal Info Function
# ===========================================================================
# Write a function that returns a dictionary with your basic info.
# Commit after this task: "Week 1: Add personal_info function"

def personal_info():
    """
    Returns a dictionary with keys: name, year, major, goal.
    Fill in your own (or your sister's) information.

    Expected output:
    {
        "name": "...",
        "year": 2,
        "major": "Computer Science",
        "goal": "Learn software engineering fundamentals"
    }
    """
    # TODO: Return a dictionary with your info
    pass


# ===========================================================================
# TASK 2 — Commit Message Validator
# ===========================================================================
# Write a function that checks if a commit message follows good conventions.
# Commit after this task: "Week 1: Add commit message validator"

def is_good_commit_message(message: str) -> bool:
    """
    Returns True if the commit message is considered good, False otherwise.

    A good commit message:
    - Is not empty
    - Is at least 10 characters long
    - Does not start with lowercase (convention: capitalize first word)
    - Is not one of the bad examples: "fix", "stuff", "update", "changes", "wip"
    - Is 72 characters or fewer (standard convention)

    Args:
        message: The commit message string to validate

    Returns:
        True if the message passes all checks, False otherwise

    Examples:
        is_good_commit_message("Add login validation")   -> True
        is_good_commit_message("fix")                    -> False
        is_good_commit_message("fixed the bug")          -> False (lowercase start)
        is_good_commit_message("")                       -> False
    """
    BAD_MESSAGES = {"fix", "stuff", "update", "changes", "wip", "asdf"}

    # TODO: Implement the validation logic
    pass


# ===========================================================================
# TASK 3 — .gitignore Generator
# ===========================================================================
# Write a function that generates a .gitignore file content for a given language.
# Commit after this task: "Week 1: Add gitignore generator"

def generate_gitignore(language: str) -> str:
    """
    Returns the content of a .gitignore file for the given language.
    Supported languages: "python", "go", "node"

    Args:
        language: One of "python", "go", or "node"

    Returns:
        A string containing appropriate .gitignore entries, one per line.
        Returns an empty string for unsupported languages.

    Examples:
        generate_gitignore("python") should include "__pycache__/" and "*.pyc"
        generate_gitignore("go")     should include "*.exe" and "/vendor/"
        generate_gitignore("node")   should include "node_modules/" and "*.log"
    """
    gitignore_rules = {
        "python": [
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
        ],
        "go": [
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
        ],
        "node": [
            "# Node",
            "node_modules/",
            "*.log",
            "npm-debug.log*",
            ".env",
            "dist/",
            "build/",
            ".DS_Store",
        ],
    }

    # TODO: Look up language in gitignore_rules and return joined string
    # If language not found, return ""
    # Hint: use "\n".join(list_of_lines)
    pass


# ===========================================================================
# TASK 4 — Commit Log Formatter
# ===========================================================================
# Commit after this task: "Week 1: Add commit log formatter"

def format_commit_log(commits: list[dict]) -> str:
    """
    Takes a list of commit dictionaries and formats them like `git log --oneline`.

    Each commit dict has: "hash" (str), "message" (str), "author" (str)

    Args:
        commits: List of dicts, each with "hash", "message", "author"

    Returns:
        A formatted string, one commit per line:
        "<hash>  <message>  (<author>)"

    Example:
        commits = [
            {"hash": "a1b2c3d", "message": "Add login page", "author": "Alice"},
            {"hash": "e4f5g6h", "message": "Fix typo in README", "author": "Bob"},
        ]
        Returns:
        "a1b2c3d  Add login page  (Alice)
         e4f5g6h  Fix typo in README  (Bob)"
    """
    # TODO: Format each commit and join with newlines
    pass


# ===========================================================================
# TASK 5 — Git Stats
# ===========================================================================
# Commit after this task: "Week 1: Add git stats summary function"

def git_stats(commits: list[dict]) -> dict:
    """
    Analyzes a list of commits and returns statistics.

    Args:
        commits: List of dicts, each with "hash", "message", "author"

    Returns:
        A dictionary with:
        - "total_commits": int — total number of commits
        - "authors": list[str] — unique authors (no duplicates), sorted A-Z
        - "most_active": str — author with the most commits
                               (if tie, return the one that comes first alphabetically)

    Example:
        commits = [
            {"hash": "a1b2c3d", "message": "Init", "author": "Alice"},
            {"hash": "e4f5g6h", "message": "Add feature", "author": "Bob"},
            {"hash": "i7j8k9l", "message": "Fix bug", "author": "Alice"},
        ]
        Returns:
        {
            "total_commits": 3,
            "authors": ["Alice", "Bob"],
            "most_active": "Alice"
        }
    """
    # TODO: Implement git_stats
    pass


# ===========================================================================
# TESTS — Run these to check your work
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 1 Tests")
    print("=" * 50)

    # Task 1
    info = personal_info()
    assert isinstance(info, dict), "personal_info() should return a dict"
    assert "name" in info and "year" in info, "Missing keys in personal_info()"
    print("✓ Task 1: personal_info()")

    # Task 2
    assert is_good_commit_message("Add login validation") == True
    assert is_good_commit_message("fix") == False
    assert is_good_commit_message("") == False
    assert is_good_commit_message("fixed the bug") == False
    assert is_good_commit_message("A" * 73) == False
    print("✓ Task 2: is_good_commit_message()")

    # Task 3
    py_ignore = generate_gitignore("python")
    assert "__pycache__/" in py_ignore
    assert "*.pyc" in py_ignore
    go_ignore = generate_gitignore("go")
    assert "*.exe" in go_ignore
    assert generate_gitignore("java") == ""
    print("✓ Task 3: generate_gitignore()")

    # Task 4
    commits = [
        {"hash": "a1b2c3d", "message": "Add login page", "author": "Alice"},
        {"hash": "e4f5g6h", "message": "Fix typo", "author": "Bob"},
    ]
    log = format_commit_log(commits)
    assert "a1b2c3d" in log and "Add login page" in log and "Alice" in log
    assert "e4f5g6h" in log
    print("✓ Task 4: format_commit_log()")

    # Task 5
    commits2 = [
        {"hash": "a1b2c3d", "message": "Init", "author": "Alice"},
        {"hash": "e4f5g6h", "message": "Add feature", "author": "Bob"},
        {"hash": "i7j8k9l", "message": "Fix bug", "author": "Alice"},
    ]
    stats = git_stats(commits2)
    assert stats["total_commits"] == 3
    assert stats["authors"] == ["Alice", "Bob"]
    assert stats["most_active"] == "Alice"
    print("✓ Task 5: git_stats()")

    print()
    print("All tests passed! 🎉")
    print()
    print("NEXT STEPS:")
    print("  1. Make sure you have 5+ commits in your git log")
    print("     Run: git log --oneline")
    print("  2. Push your work to GitHub")
    print("     Run: git push origin main")


if __name__ == "__main__":
    run_tests()
