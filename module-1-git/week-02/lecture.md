# Week 2 — Branching & Collaboration

## The Problem with Working on `main`

Last week you committed directly to `main`. That works when you're alone and making small changes. But imagine:

- You're halfway through a new feature and a critical bug needs fixing right now
- Two engineers are both working on the same file
- You want to try a risky refactor without breaking the working version

**Branches** solve all of this. A branch is an independent line of development — a parallel copy of your code that you can work on without touching the stable version.

---

## How Branches Work

Think of your commit history as a timeline. `main` is the "official" timeline. When you create a branch, you fork off into a separate timeline. Changes on that branch don't affect `main` until you explicitly merge them.

```
main:     A --- B --- C
                      \
feature:               D --- E --- F
```

When feature work is done, you merge it back:

```
main:     A --- B --- C ----------- G   (merge commit)
                      \           /
feature:               D --- E --- F
```

---

## Essential Branch Commands

| Command | What it does |
|---------|-------------|
| `git branch` | List all branches |
| `git branch <name>` | Create a new branch |
| `git checkout <name>` | Switch to a branch |
| `git checkout -b <name>` | Create AND switch in one step (most common) |
| `git switch <name>` | Modern alternative to checkout |
| `git switch -c <name>` | Modern: create and switch |
| `git merge <name>` | Merge named branch into current branch |
| `git branch -d <name>` | Delete a branch (safe — won't delete unmerged work) |

---

## The Feature Branch Workflow

This is how most teams work:

```bash
# 1. Start from an up-to-date main
git checkout main
git pull origin main

# 2. Create a feature branch
git checkout -b feature/add-search

# 3. Do your work and commit
git add .
git commit -m "Add search bar component"

# 4. Push the branch to GitHub
git push origin feature/add-search

# 5. Open a Pull Request on GitHub
# 6. Get code review (or review it yourself)
# 7. Merge into main via GitHub UI
# 8. Delete the feature branch
git branch -d feature/add-search
```

**Branch naming conventions:**
- `feature/short-description` — new features
- `fix/bug-description` — bug fixes
- `chore/task-description` — maintenance work

---

## Merge Conflicts

A **merge conflict** happens when two branches have changed the same lines of a file differently. Git can't decide which version to keep, so it asks you to resolve it manually.

**What a conflict looks like in your file:**

```
<<<<<<< HEAD
result = value * 2
=======
result = value * 2 + 1
>>>>>>> feature/fix-calculation
```

- `<<<<<<< HEAD` — your current branch's version
- `=======` — the divider
- `>>>>>>> feature/fix-calculation` — the incoming branch's version

**How to resolve it:**
1. Edit the file — delete the conflict markers and keep the correct code
2. `git add <file>` — mark the conflict as resolved
3. `git commit` — complete the merge

---

## Pull Requests (PRs)

A **Pull Request** is a GitHub feature, not a Git feature. It's a formal proposal to merge one branch into another. PRs give your team a chance to:

- Review the changes before they hit `main`
- Leave comments and suggestions
- Run automated tests
- Discuss the approach

Even if you're working solo, practicing PRs builds a good habit. Your PR description should explain **what** changed and **why**.

**Good PR template:**
```
## What does this PR do?
Adds a search bar to the home page that filters results in real-time.

## Why?
Users were struggling to find content — this was the top user complaint.

## Testing
- Tested manually with 50+ item lists
- Edge case: empty search shows all results
```

---

## Rebase vs. Merge

You'll hear about `git rebase` as an alternative to merge. Here's the quick version:

- **Merge** — keeps the full history, creates a merge commit. Honest about what happened.
- **Rebase** — rewrites history to make it look like your branch was always based on the latest main. Cleaner log, but rewrites history.

For now: **use merge**. Learn rebase once you're comfortable with the basics.

---

## This Week's Goal

By the end of Week 2 you should be able to:
- Create and switch between branches
- Simulate and resolve a merge conflict
- Open a pull request on GitHub
- Understand the feature branch workflow

Move on to the exercise when you're ready. →
