"""
Week 6 Exercise — Linked Lists
================================
Build a singly linked list from scratch, then solve linked list problems.

Run with:  python exercise_python.py
"""


# ===========================================================================
# NODE & LINKED LIST — Build these first
# ===========================================================================

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value})"


class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def append(self, value) -> None:
        """Add value to the end of the list. O(n)."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            # TODO: Traverse to the last node and set its .next
            pass
        self._size += 1

    def prepend(self, value) -> None:
        """Add value to the front of the list. O(1)."""
        # TODO: Create new node, point it to current head, update head
        self._size += 1

    def delete(self, value) -> bool:
        """
        Remove the first occurrence of value. Return True if found, False if not.
        """
        # TODO: Handle edge cases:
        # - Empty list
        # - Value is at the head
        # - Value is somewhere in the middle
        pass

    def search(self, value) -> bool:
        """Return True if value exists in the list."""
        # TODO: Traverse and check each node
        pass

    def to_list(self) -> list:
        """Convert linked list to a Python list (for easy testing)."""
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return result

    def __repr__(self) -> str:
        nodes = self.to_list()
        return " → ".join(str(v) for v in nodes) + " → None"


# ===========================================================================
# TASK 1 — Reverse a Linked List
# ===========================================================================

def reverse_list(head: Node) -> Node:
    """
    Reverse a linked list in place. Return the new head.

    Before: 1 → 2 → 3 → 4 → None
    After:  4 → 3 → 2 → 1 → None

    Must be O(n) time, O(1) space.
    """
    # TODO: Use the three-pointer technique:
    # prev = None, current = head
    # While current: save next, reverse pointer, advance both
    pass


# ===========================================================================
# TASK 2 — Find Middle Node
# ===========================================================================

def find_middle(head: Node) -> Node:
    """
    Find the middle node of a linked list in ONE pass (no second traversal).
    If even number of nodes, return the second middle.

    Examples:
        1 → 2 → 3 → None          →  Node(2)
        1 → 2 → 3 → 4 → None      →  Node(3)  (second middle)
        1 → None                   →  Node(1)

    Hint: slow/fast pointer technique.
    """
    # TODO: slow moves 1 step, fast moves 2 steps
    # When fast reaches end, slow is at middle
    pass


# ===========================================================================
# TASK 3 — Detect Cycle
# ===========================================================================

def has_cycle(head: Node) -> bool:
    """
    Return True if the linked list has a cycle (a node points back to a
    previous node), False otherwise.

    Must be O(n) time, O(1) space (no hash set allowed).
    Hint: Floyd's cycle detection — slow/fast pointers.
    If there's a cycle, fast will eventually catch up to slow.
    """
    # TODO: Move slow 1 step, fast 2 steps
    # If they ever point to the same node, there's a cycle
    pass


# ===========================================================================
# TASK 4 — Remove Nth from End
# ===========================================================================

def remove_nth_from_end(head: Node, n: int) -> Node:
    """
    Remove the nth node from the END of the list in ONE pass.
    Return the new head.

    Example:
        List: 1 → 2 → 3 → 4 → 5, n=2
        Remove 4 (2nd from end)
        Result: 1 → 2 → 3 → 5

    Hint: Use two pointers. Move the first pointer n steps ahead.
    Then move both until first reaches the end.
    The second pointer will be just before the node to remove.
    """
    # TODO: Two-pointer one-pass approach
    # Use a dummy head node to simplify edge cases (removing the actual head)
    pass


# ===========================================================================
# TASK 5 — Merge Two Sorted Lists
# ===========================================================================

def merge_sorted_lists(l1: Node, l2: Node) -> Node:
    """
    Merge two sorted linked lists into one sorted list.
    Return the head of the merged list.

    Example:
        l1: 1 → 2 → 4 → None
        l2: 1 → 3 → 4 → None
        Result: 1 → 1 → 2 → 3 → 4 → 4 → None

    Must be O(n + m) time.
    """
    # TODO: Use a dummy head to simplify code.
    # Compare l1.value and l2.value; attach the smaller one.
    # Attach the remaining list when one runs out.
    pass


# ===========================================================================
# HELPER — Build a linked list from a Python list
# ===========================================================================

def build_list(values: list) -> Node:
    """Helper: create a linked list from a Python list. Returns head."""
    if not values:
        return None
    head = Node(values[0])
    current = head
    for v in values[1:]:
        current.next = Node(v)
        current = current.next
    return head


def list_to_array(head: Node) -> list:
    """Helper: convert linked list to Python list."""
    result = []
    current = head
    while current:
        result.append(current.value)
        current = current.next
    return result


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 6 Tests")
    print("=" * 50)

    # LinkedList class
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.prepend(0)
    assert ll.to_list() == [0, 1, 2, 3], f"Got {ll.to_list()}"
    assert len(ll) == 4
    assert ll.search(2) == True
    assert ll.search(99) == False
    ll.delete(2)
    assert ll.to_list() == [0, 1, 3]
    ll.delete(0)   # delete head
    assert ll.to_list() == [1, 3]
    print("✓ LinkedList class")

    # Task 1 — Reverse
    head = build_list([1, 2, 3, 4, 5])
    new_head = reverse_list(head)
    assert list_to_array(new_head) == [5, 4, 3, 2, 1]
    single = build_list([1])
    assert list_to_array(reverse_list(single)) == [1]
    print("✓ Task 1: reverse_list()")

    # Task 2 — Middle
    h = build_list([1, 2, 3])
    assert find_middle(h).value == 2
    h = build_list([1, 2, 3, 4])
    assert find_middle(h).value == 3
    h = build_list([1])
    assert find_middle(h).value == 1
    print("✓ Task 2: find_middle()")

    # Task 3 — Cycle detection
    h = build_list([1, 2, 3, 4])
    assert has_cycle(h) == False
    # Create a cycle: 4 → 2
    h2 = build_list([1, 2, 3, 4])
    n2 = h2.next           # node with value 2
    n4 = h2.next.next.next # node with value 4
    n4.next = n2           # create cycle
    assert has_cycle(h2) == True
    print("✓ Task 3: has_cycle()")

    # Task 4 — Remove nth from end
    h = build_list([1, 2, 3, 4, 5])
    new_h = remove_nth_from_end(h, 2)
    assert list_to_array(new_h) == [1, 2, 3, 5]
    h = build_list([1])
    new_h = remove_nth_from_end(h, 1)
    assert list_to_array(new_h) == []
    print("✓ Task 4: remove_nth_from_end()")

    # Task 5 — Merge sorted
    l1 = build_list([1, 2, 4])
    l2 = build_list([1, 3, 4])
    merged = merge_sorted_lists(l1, l2)
    assert list_to_array(merged) == [1, 1, 2, 3, 4, 4]
    print("✓ Task 5: merge_sorted_lists()")

    print()
    print("All tests passed! 🎉")


if __name__ == "__main__":
    run_tests()
