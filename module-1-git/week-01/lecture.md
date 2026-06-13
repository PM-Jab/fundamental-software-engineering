# Week 1 — Git Fundamentals

## Why Git Exists

Imagine you're writing a paper. You save `essay_final.docx`, then `essay_final_v2.docx`, then `essay_ACTUALLY_final.docx`. Sound familiar?

Now imagine you're working on code with three other engineers, all editing the same files at the same time. Without a system to track changes, you'd overwrite each other's work constantly.

**Git solves both problems.** It's a version control system — a tool that tracks every change you make to your files, who made it, when, and why. Every professional software team uses it. Learning Git is not optional.

---

## Core Concepts

### The Three Areas

When you work with Git, your files live in one of three places:

```
Working Directory  →  Staging Area  →  Repository
  (your files)        (git add)        (git commit)
```

- **Working Directory**: Files on your computer as you edit them.
- **Staging Area** (also called the index): A "draft" of your next commit. You choose exactly which changes to include.
- **Repository**: The permanent record. Every commit here is saved forever.

Think of it like writing an email:
- Working Directory = notes you're drafting
- Staging Area = the email you've composed but not sent
- Repository = your Sent folder

### Commits

A **commit** is a snapshot of your staged changes, plus a message explaining what changed. Good commits are:

1. **Small** — one logical change per commit
2. **Descriptive** — the message answers "what does this commit do?"
3. **Frequent** — commit often, don't wait until everything is "done"

**Bad commit message:** `stuff` `fix` `asdfgh`  
**Good commit message:** `Add input validation to login form` `Fix off-by-one error in binary search`

The convention is to write commit messages in the **imperative mood** — as if you're giving an instruction:
> "Add feature" not "Added feature"  
> "Fix bug" not "Fixed bug"

### The .gitignore File

Some files should never be committed — compiled binaries, secret keys, dependency folders, editor temp files. The `.gitignore` file tells Git to ignore them.

```
# Example .gitignore for Python
__pycache__/
*.pyc
.env
venv/
.DS_Store
```

---

## Essential Commands

| Command | What it does |
|---------|-------------|
| `git init` | Create a new Git repository in the current folder |
| `git status` | Show what's changed and what's staged |
| `git add <file>` | Stage a file (or `git add .` to stage everything) |
| `git commit -m "message"` | Commit staged changes with a message |
| `git log` | Show commit history |
| `git log --oneline` | Compact view of history |
| `git diff` | Show unstaged changes |
| `git diff --staged` | Show staged changes |

---

## Connecting to GitHub

Git is the tool on your computer. **GitHub** is a website that hosts your Git repositories in the cloud. They're separate things — Git doesn't require GitHub — but together they're how the whole industry shares code.

To push your local repo to GitHub:

```bash
# 1. Create a repo on github.com (click "New repository")
# 2. Connect your local repo to it
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 3. Push your commits
git push -u origin main
```

---

## Common Mistakes (and How to Fix Them)

**Committed the wrong file?**
```bash
git reset HEAD~1          # Undo last commit, keep changes staged
git reset --soft HEAD~1   # Same thing
```

**Want to discard changes to a file?**
```bash
git checkout -- filename.py
# or (modern syntax)
git restore filename.py
```

**Forgot to add something to your last commit?**
```bash
git add forgotten_file.py
git commit --amend --no-edit   # Adds it to the previous commit
```

---

## This Week's Goal

By the end of Week 1 you should be able to:
- Initialize a repo, make commits, and push to GitHub
- Write clear, professional commit messages
- Use `.gitignore` correctly
- Read `git log` and understand the history

Move on to the exercise when you're ready. →
