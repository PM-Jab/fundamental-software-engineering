"""
Week 7 Exercise — Stacks & Queues
====================================
Build stacks and queues from scratch, then solve classic problems.

Run with:  python exercise_python.py
"""

from collections import deque


# ===========================================================================
# TASK 1 — Stack with Minimum
# ===========================================================================

class MinStack:
    """
    A stack that supports push, pop, peek, and get_min — all in O(1) time.

    The trick: maintain a second stack that tracks the current minimum
    at every level. When you push, also push to min_stack if new value
    is <= current min. When you pop, also pop from min_stack if popped
    value equals current min.
    """

    def __init__(self):
        self.stack = []
        self.min_stack = []   # tracks minimums

    def push(self, value: int) -> None:
        """Push value onto the stack."""
        # TODO:
        # 1. Push value to self.stack
        # 2. If min_stack is empty OR value <= min_stack[-1]:
        #       push value to min_stack too
        pass

    def pop(self) -> int:
        """Remove and return top element."""
        # TODO:
        # 1. Pop from self.stack
        # 2. If popped value == self.min_stack[-1]: pop from min_stack too
        # 3. Return the popped value
        pass

    def peek(self) -> int:
        """Return top element without removing."""
        # TODO
        pass

    def get_min(self) -> int:
        """Return the current minimum element in O(1)."""
        # TODO: Return the top of min_stack
        pass

    def is_empty(self) -> bool:
        return len(self.stack) == 0


# ===========================================================================
# TASK 2 — Queue Using Two Stacks
# ===========================================================================

class QueueFromStacks:
    """
    Implement a queue (FIFO) using only two stacks.

    Idea:
    - inbox: items arrive here (push)
    - outbox: items leave from here (pop for dequeue)
    - When outbox is empty and we need to dequeue:
        pour all items from inbox to outbox (this reverses their order)
    """

    def __init__(self):
        self.inbox = []
        self.outbox = []

    def enqueue(self, value: int) -> None:
        """Add value to the back of the queue."""
        # TODO: Push to inbox
        pass

    def dequeue(self) -> int:
        """Remove and return the front element."""
        # TODO:
        # If outbox is empty: move all items from inbox to outbox
        # Then pop from outbox
        # If both are empty: raise IndexError("Queue is empty")
        pass

    def peek(self) -> int:
        """Return front element without removing."""
        # TODO: Same logic as dequeue, but don't pop — just return outbox[-1]
        pass

    def is_empty(self) -> bool:
        return len(self.inbox) == 0 and len(self.outbox) == 0


# ===========================================================================
# TASK 3 — Valid Parentheses
# ===========================================================================

def is_valid_parentheses(s: str) -> bool:
    """
    Given a string containing only '(', ')', '{', '}', '[', ']',
    determine if the brackets are valid.

    Valid means:
    - Every open bracket has a matching close bracket of the same type
    - Brackets are closed in the correct order

    Examples:
        is_valid_parentheses("()")        → True
        is_valid_parentheses("()[]{}")    → True
        is_valid_parentheses("(]")        → False
        is_valid_parentheses("([)]")      → False
        is_valid_parentheses("{[]}")      → True

    Use a stack.
    """
    stack = []
    matching = {')': '(', '}': '{', ']': '['}

    # TODO:
    # For each character:
    #   If it's an open bracket: push to stack
    #   If it's a close bracket:
    #     If stack is empty OR stack top != matching[char]: return False
    #     Else: pop from stack
    # Return True if stack is empty at the end
    pass


# ===========================================================================
# TASK 4 — Daily Temperatures
# ===========================================================================

def daily_temperatures(temperatures: list[int]) -> list[int]:
    """
    Given daily temperatures, return an array where each element is
    the number of days until a warmer temperature.
    If no warmer day exists, put 0.

    Example:
        temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
        Output:        [ 1,  1,  4,  2,  1,  1,  0,  0]
        (73 → wait 1 day for 74; 75 → wait 4 days for 76; etc.)

    Use a monotonic stack storing indices.
    """
    n = len(temperatures)
    result = [0] * n
    stack = []   # stores indices of days we haven't found a warmer day for yet

    # TODO:
    # For each day i:
    #   While stack not empty AND temperatures[i] > temperatures[stack[-1]]:
    #     prev_idx = stack.pop()
    #     result[prev_idx] = i - prev_idx
    #   Push i to stack
    pass


# ===========================================================================
# TASK 5 — Evaluate Reverse Polish Notation
# ===========================================================================

def eval_rpn(tokens: list[str]) -> int:
    """
    Evaluate an expression in Reverse Polish Notation (postfix notation).

    Operators: '+', '-', '*', '/'
    Division truncates toward zero.

    Examples:
        eval_rpn(["2","1","+","3","*"])   → 9    ((2+1)*3 = 9)
        eval_rpn(["4","13","5","/","+"])  → 6    (4 + (13/5) = 4+2 = 6)
        eval_rpn(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]) → 22

    Algorithm:
    - Scan tokens left to right
    - If number: push to stack
    - If operator: pop two numbers, apply operator, push result
    """
    stack = []
    operators = {'+', '-', '*', '/'}

    # TODO: Implement RPN evaluation
    # For division: int(a / b) truncates toward zero in Python
    pass


# ===========================================================================
# TESTS
# ===========================================================================

def run_tests():
    print("=" * 50)
    print("Running Week 7 Tests")
    print("=" * 50)

    # Task 1 — MinStack
    ms = MinStack()
    ms.push(5)
    ms.push(3)
    ms.push(7)
    ms.push(2)
    assert ms.get_min() == 2
    assert ms.peek() == 2
    ms.pop()
    assert ms.get_min() == 3
    ms.pop()
    assert ms.get_min() == 3
    ms.pop()
    assert ms.get_min() == 5
    print("✓ Task 1: MinStack")

    # Task 2 — QueueFromStacks
    q = QueueFromStacks()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    q.enqueue(4)
    assert q.dequeue() == 3
    assert q.dequeue() == 4
    assert q.is_empty() == True
    print("✓ Task 2: QueueFromStacks")

    # Task 3 — Valid Parentheses
    assert is_valid_parentheses("()") == True
    assert is_valid_parentheses("()[]{}") == True
    assert is_valid_parentheses("(]") == False
    assert is_valid_parentheses("([)]") == False
    assert is_valid_parentheses("{[]}") == True
    assert is_valid_parentheses("") == True
    print("✓ Task 3: is_valid_parentheses()")

    # Task 4 — Daily Temperatures
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    print("✓ Task 4: daily_temperatures()")

    # Task 5 — RPN
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["3"]) == 3
    print("✓ Task 5: eval_rpn()")

    print()
    print("All tests passed! 🎉")


if __name__ == "__main__":
    run_tests()
