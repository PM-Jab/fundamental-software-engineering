# Fundamental Software Engineering — 12-Week Course Plan

**Instructor persona:** Professor with a CS background from a top US university and hands-on startup engineering experience.  
**Student:** Second-year college student. Knows Python basics — functions, if-else, loops.  
**Primary language:** Python  
**Bonus track:** Every coding task has a Go (Golang) equivalent, so a Go-familiar mentor can pair-code or review side-by-side.  
**Duration:** 12 weeks · ~8–10 hours/week (lecture reading + exercises + project work)

---

## Course Philosophy

> "You don't learn software engineering by watching — you learn it by shipping."

Each week combines **concept** (why it matters), **mechanics** (how it works), and **craft** (how professionals actually use it). By the end, your sister won't just know the theory — she'll have a portfolio of real, working artifacts.

---

## Learning Outcomes

By the end of Week 12, the student will be able to:

1. Use Git confidently for solo and collaborative work — branching, merging, pull requests, and resolving conflicts.
2. Build and structure a multi-page website with semantic HTML and understand how the web works.
3. Implement core data structures (arrays, linked lists, stacks, queues, hash tables, trees) from scratch in both Python and Go.
4. Analyze algorithm complexity using Big-O notation and implement fundamental sorting and searching algorithms.
5. Apply the above skills in a capstone project that resembles real startup engineering work.

---

## Course Modules

### Module 1 — Version Control with Git (Weeks 1–2)

**Why it matters:** Every engineering team on Earth uses Git. Before you write a single line of production code, you need to know how to track it, share it, and undo mistakes.

| Week | Topic | Key Concepts |
|------|-------|--------------|
| 1 | Git Fundamentals | `init`, `add`, `commit`, `log`, `diff`, `.gitignore`, commit messages |
| 2 | Branching & Collaboration | `branch`, `merge`, `rebase`, pull requests, resolving merge conflicts, GitHub workflow |

**Weekly exercises (Python + Go):**
- Week 1: Initialize a repo, make structured commits, write a `.gitignore` for a Python project AND a Go project.
- Week 2: Create a feature branch, simulate a merge conflict, resolve it, open a pull request on GitHub.

**Milestone:** A GitHub profile with a clean, well-documented repo demonstrating proper commit hygiene.

---

### Module 2 — HTML & How the Web Works (Weeks 3–4)

**Why it matters:** The web is the platform. Whether you end up in frontend, backend, or data — you need to know what a browser actually renders and why.

| Week | Topic | Key Concepts |
|------|-------|--------------|
| 3 | HTML Foundations | Document structure, semantic tags, forms, tables, accessibility basics, DevTools |
| 4 | Building a Real Page | Multi-page sites, linking, images, meta tags, how HTTP requests work (GET/POST intro) |

**Weekly exercises:**
- Week 3: Build a personal bio page using only semantic HTML. No CSS yet — structure first.
- Week 4: Build a 3-page mini-site (Home, About, Projects). Host it on GitHub Pages.

> **Note:** This module is HTML-only (no Python/Go). A bonus Go task is included: write a tiny Go HTTP server that serves the HTML files, so the student sees the client-server split firsthand.

**Milestone:** A live personal website on GitHub Pages.

---

### Module 3 — Data Structures (Weeks 5–9)

**Why it matters:** Data structures are the vocabulary of software. Choosing the wrong one makes your code slow, fragile, and expensive. Knowing them cold is what separates juniors from engineers.

| Week | Topic | Structures Covered |
|------|-------|--------------------|
| 5 | Arrays & Strings | Static arrays, dynamic arrays (Python list internals), slices in Go, two-pointer technique |
| 6 | Linked Lists | Singly linked list, doubly linked list, traversal, insertion, deletion |
| 7 | Stacks & Queues | Stack (LIFO), queue (FIFO), deque, real-world use cases (undo/redo, BFS) |
| 8 | Hash Tables | Hash functions, collision handling (chaining vs. open addressing), Python dict internals, Go maps |
| 9 | Trees | Binary trees, binary search trees (BST), traversals (in/pre/post-order), depth vs. breadth |

**Each week includes:**
- Conceptual explanation with diagrams
- From-scratch Python implementation
- Equivalent Go implementation (bonus task)
- 3–5 LeetCode-style practice problems using the structure

**Milestone:** A "Data Structures Library" repo — each structure implemented from scratch in both Python and Go, with tests.

---

### Module 4 — Algorithms (Weeks 10–11)

**Why it matters:** Algorithms are how you think. Big-O is how you argue. Together they let you write code that scales — and pass technical interviews.

| Week | Topic | Algorithms Covered |
|------|-------|--------------------|
| 10 | Sorting & Searching | Bubble sort, selection sort, insertion sort, merge sort, quicksort, binary search, Big-O analysis |
| 11 | Recursion & Problem Solving | Recursion fundamentals, divide-and-conquer, dynamic programming intro (memoization), greedy intro |

**Each week includes:**
- Step-by-step walkthroughs with complexity analysis
- Python implementation with timing benchmarks
- Go implementation (bonus task)
- Problem set: 4–6 algorithm problems of increasing difficulty

**Milestone:** Solve 20 curated problems on LeetCode (Easy → Medium), tracked in a personal log.

---

### Module 5 — Capstone Project (Week 12)

**Why it matters:** Real engineering is integration — it's never just one skill.

**Project: "StudyTracker CLI"**

Build a command-line app that lets a student track their study sessions, topics, and progress. The app must:

- Store data using an appropriate data structure (hash table + linked list)
- Accept Git commits throughout the week with meaningful messages
- Have a clean HTML "report" page it generates from saved data
- Include at least one sorting algorithm for ranking topics by time spent

**Deliverables:**
1. GitHub repo with proper branching history
2. Working Python CLI application
3. Bonus: Go port of the core data layer
4. A static HTML report page auto-generated from the data
5. A short README that explains architecture decisions

---

## Weekly Rhythm

Each week follows the same structure:

```
Monday    — Read the concept doc + watch/read references (~1.5 hrs)
Tuesday   — Work through the guided Python exercise (~2 hrs)
Wednesday — Attempt the Go bonus task (~1.5 hrs)
Thursday  — Practice problems / LeetCode (~2 hrs)
Friday    — Review, clean up code, commit to GitHub (~1 hr)
Weekend   — Rest or get ahead on next week
```

---

## Grading & Progress Tracking

| Component | Weight | Description |
|-----------|--------|-------------|
| Weekly exercises | 40% | One per week, committed to GitHub |
| Go bonus tasks | 20% | Optional but strongly encouraged |
| Milestone projects | 25% | End-of-module deliverables |
| Capstone project | 15% | Week 12 final project |

---

## Recommended Tools & Setup

| Tool | Purpose |
|------|---------|
| Git + GitHub | Version control, portfolio |
| VS Code | Primary editor |
| Python 3.11+ | Primary language |
| Go 1.22+ | Bonus language |
| LeetCode (free tier) | Algorithm practice |
| GitHub Pages | Host HTML projects |

---

## Reference Materials (Free)

- **Git:** [Pro Git Book](https://git-scm.com/book/en/v2) (free online)
- **HTML:** [MDN Web Docs](https://developer.mozilla.org)
- **Data Structures & Algorithms:** *Introduction to Algorithms* (CLRS) for theory; *Grokking Algorithms* for readable walkthroughs
- **Python:** Official docs + *Fluent Python* for deeper dives
- **Go:** [A Tour of Go](https://go.dev/tour/) (free, interactive)
- **LeetCode:** Curated problem list provided each week

---

## A Note from the Professor

> Software engineering is a craft, not a subject. The students I've seen succeed — both in school and at the startups I've built — were the ones who **shipped things**, broke them, fixed them, and kept going. Every concept in this course exists because some engineer needed to solve a real problem. Keep that in mind when the theory feels abstract.
>
> Your brother is already a Go engineer. That's a resource most learners don't have. Use it.

---

*Course content will be built week-by-week in this folder once you approve this plan.*
