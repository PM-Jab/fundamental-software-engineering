# Week 8 — Hash Tables

## The O(1) Lookup Problem

So far, to find a value in an unsorted array, you check each element — O(n). Even in a sorted array, binary search gives O(log n). But what if you need to look up millions of values per second?

Hash tables solve this. A hash table gives you **O(1) average-case** lookup, insertion, and deletion.

---

## How Hash Tables Work

A hash table is an array of fixed size. To store a key-value pair:

1. **Hash the key** — run it through a hash function that converts it to an integer
2. **Take the modulo** — `index = hash(key) % table_size`
3. **Store the value** at that index

To retrieve:
1. Hash the same key → same index
2. Return what's stored there

```
Key: "alice"
Hash function → 29485829
29485829 % 8 → index 5

Table: [_, _, _, _, _, ("alice", 42), _, _]
                            ^
                          index 5
```

---

## Hash Functions

A good hash function:
- Is **deterministic**: same input → same output, always
- Is **fast** to compute
- **Distributes evenly**: keys spread across all available indices
- **Minimizes collisions**: different keys produce different indices

Python's built-in `hash()` function handles this for you. You never implement hash functions from scratch in production — but you need to understand them to reason about performance.

**What is hashable in Python?**
- Immutable types: `int`, `float`, `str`, `tuple`, `frozenset` ✓
- Mutable types: `list`, `dict`, `set` ✗ (can't hash them)

---

## Collisions

A **collision** happens when two different keys hash to the same index. It's inevitable — there are infinite possible keys but a finite number of table slots.

### Chaining (most common)
Each slot holds a linked list. Colliding items are added to that list.

```
index 3: → [("alice", 42)] → [("carol", 19)] → None
```

Lookup: hash → index → search the chain. Average O(1), worst case O(n) if everything collides.

### Open Addressing
If a slot is taken, probe for the next empty slot (linear probing, quadratic probing, or double hashing).

Python's `dict` uses a variant of open addressing with random probing.

---

## Load Factor and Resizing

**Load factor** = (number of items) / (table size)

When the load factor gets too high (say, > 0.75):
- Collisions become frequent
- Performance degrades

Solution: **rehash** — create a larger table and re-insert everything. Python dicts do this automatically. The amortized cost is still O(1).

---

## Python dict — The Swiss Army Knife

Python's `dict` is a highly optimized hash table. Use it constantly.

```python
# Creating
d = {}
d = dict()
d = {"name": "Alice", "age": 20}

# Insert / Update — O(1)
d["score"] = 95
d["score"] = 98   # update existing

# Lookup — O(1)
name = d["name"]          # raises KeyError if missing
age = d.get("age", 0)     # returns 0 if "age" missing (safe)

# Delete — O(1)
del d["score"]

# Check existence — O(1)
if "name" in d: ...

# Iterate
for key in d: ...
for key, value in d.items(): ...
for value in d.values(): ...

# Useful patterns
from collections import defaultdict
counts = defaultdict(int)   # missing keys default to 0
counts["a"] += 1

from collections import Counter
Counter("hello")   # Counter({'l': 2, 'h': 1, 'e': 1, 'o': 1})
```

---

## Python set — Hash Table Without Values

A `set` is a hash table that stores keys only (no values). Membership testing is O(1).

```python
seen = set()
seen.add(5)
5 in seen       # True — O(1)
seen.remove(5)

# Set operations
a = {1, 2, 3}
b = {2, 3, 4}
a & b           # intersection: {2, 3}
a | b           # union: {1, 2, 3, 4}
a - b           # difference: {1}
```

---

## Go Maps

Go's built-in `map` is a hash table:

```go
// Create
m := map[string]int{}
m := make(map[string]int)

// Insert / update
m["alice"] = 42

// Lookup (safe — returns zero value if missing)
age := m["alice"]

// Check existence
age, ok := m["alice"]
if ok { /* key exists */ }

// Delete
delete(m, "alice")

// Iterate
for key, value := range m { ... }
```

**Important:** Map iteration order in Go is randomized by design. Never depend on it.

---

## This Week's Practice Problems

1. Group anagrams: given a list of strings, group them if they're anagrams
2. Top K frequent elements: find the k most frequent numbers
3. Subarray sum equals k: count subarrays that sum to exactly k
4. Longest substring without repeating characters
5. Word pattern: check if a string follows a given pattern (e.g., "abba" matches "dog cat cat dog")
