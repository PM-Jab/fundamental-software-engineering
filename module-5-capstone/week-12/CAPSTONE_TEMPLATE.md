# Capstone: StudyTracker

**GitHub repo:** (paste URL here)  
**Completed:** (date)

---

## What I Built

(2–3 sentences describing your StudyTracker. What does it do? What problem does it solve?)

---

## Data Structures Used

**Hash table (Python dict):**
Used for `by_topic` in `SessionStore`. Gives O(1) lookup when retrieving sessions for a specific topic, rather than scanning the entire session list.

**Stack:**
Used for `_undo_stack`. The last session logged is the first to be undone — classic LIFO behavior.

**Dynamic array (Python list):**
Used for `sessions`. Allows O(1) append when logging new sessions and O(1) access by index for recent sessions.

*(Update these with your actual implementation notes.)*

---

## Sorting

I used (merge sort / insertion sort) from my Week 10 implementation to sort topics by total time. I chose this because (reason).

---

## HTML Report

The generated `report.html` uses semantic HTML from Module 2: `<header>`, `<main>`, `<section>`, `<table>`, `<footer>`. It validates at validator.w3.org with (0 errors / N errors — fixed by doing X).

---

## Git History

My repo demonstrates the feature branch workflow:
- feature/session-store: (N commits)
- feature/summary-view: (N commits)
- feature/undo-stack: (N commits)
- feature/html-report: (N commits)

---

## Go Bonus Port

(Did you complete the Go bonus? What did you implement?)

---

## Hardest Part

(What was the most challenging thing to figure out?)

---

## What I'd Add Next

(If you had another week, what would you build?)

---

## What I Learned in This Course

(3–5 sentences. Be honest — this is for you, not a grade.)
