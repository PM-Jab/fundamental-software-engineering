"""
StudyTracker CLI — Starter Code
==================================
Complete the TODOs to build the full application.

Usage:
    python tracker.py log "Data Structures" 45
    python tracker.py summary
    python tracker.py recent 5
    python tracker.py undo
    python tracker.py stats "Data Structures"
    python tracker.py report
"""

import json
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path


# ===========================================================================
# DATA MODEL
# ===========================================================================

@dataclass
class Session:
    topic: str
    minutes: int
    timestamp: str   # ISO format: "2025-06-15T14:30:00"

    @classmethod
    def now(cls, topic: str, minutes: int) -> "Session":
        return cls(
            topic=topic,
            minutes=minutes,
            timestamp=datetime.now().isoformat(timespec='seconds')
        )

    def formatted_time(self) -> str:
        """Return minutes as '1h 30m' or '45m'."""
        if self.minutes >= 60:
            hours = self.minutes // 60
            mins = self.minutes % 60
            return f"{hours}h {mins}m" if mins else f"{hours}h"
        return f"{self.minutes}m"


# ===========================================================================
# SESSION STORE
# ===========================================================================

class SessionStore:
    """
    Manages all study sessions.
    Uses a dict (hash table) for fast topic lookups.
    Uses a stack for undo functionality.
    """

    DATA_FILE = Path("sessions.json")

    def __init__(self):
        self.sessions: list[Session] = []
        self.by_topic: dict[str, list[Session]] = {}   # hash table: topic → sessions
        self._undo_stack: list[Session] = []            # stack for undo
        self._load()

    def _load(self) -> None:
        """Load sessions from JSON file."""
        if not self.DATA_FILE.exists():
            return
        with open(self.DATA_FILE) as f:
            data = json.load(f)
        for d in data:
            self._add_to_memory(Session(**d))

    def _save(self) -> None:
        """Save sessions to JSON file."""
        with open(self.DATA_FILE, "w") as f:
            json.dump([asdict(s) for s in self.sessions], f, indent=2)

    def _add_to_memory(self, session: Session) -> None:
        """Add a session to both the list and the hash table."""
        self.sessions.append(session)
        if session.topic not in self.by_topic:
            self.by_topic[session.topic] = []
        self.by_topic[session.topic].append(session)

    def log(self, topic: str, minutes: int) -> Session:
        """
        Add a new study session.
        Push to undo_stack so we can undo it later.
        Save to file.
        """
        # TODO:
        # 1. Create session: Session.now(topic, minutes)
        # 2. Add to memory
        # 3. Push to _undo_stack
        # 4. Save to file
        # 5. Return the session
        pass

    def undo(self) -> Session | None:
        """
        Remove the most recently added session.
        Return the removed session, or None if nothing to undo.
        """
        # TODO:
        # 1. If _undo_stack is empty: return None
        # 2. Pop from _undo_stack
        # 3. Remove from self.sessions (last occurrence matching topic+timestamp)
        # 4. Rebuild by_topic (easiest: clear and re-add all sessions)
        # 5. Save to file
        # 6. Return popped session
        pass

    def _rebuild_by_topic(self) -> None:
        """Rebuild the by_topic dict from self.sessions."""
        self.by_topic = {}
        for s in self.sessions:
            if s.topic not in self.by_topic:
                self.by_topic[s.topic] = []
            self.by_topic[s.topic].append(s)

    def get_topic_totals(self) -> list[tuple[str, int]]:
        """
        Return a list of (topic, total_minutes) tuples,
        sorted by total_minutes descending.
        Use YOUR sorting implementation from Week 10, not Python's sorted().
        """
        # TODO:
        # 1. Build list of (topic, total_minutes) from by_topic
        # 2. Sort using merge_sort or insertion_sort on the second element
        pass

    def recent(self, n: int) -> list[Session]:
        """Return the n most recent sessions."""
        return self.sessions[-n:] if n < len(self.sessions) else self.sessions[:]

    def get_topic_stats(self, topic: str) -> dict | None:
        """
        Return stats for a topic:
        - sessions: list of Session
        - total_minutes: int
        - avg_minutes: float
        - session_count: int
        Return None if topic not found.
        """
        if topic not in self.by_topic:
            return None
        sessions = self.by_topic[topic]
        total = sum(s.minutes for s in sessions)
        return {
            "sessions": sessions,
            "total_minutes": total,
            "avg_minutes": total / len(sessions),
            "session_count": len(sessions),
        }


# ===========================================================================
# SORTING (from Week 10 — use YOUR implementation)
# ===========================================================================

def merge_sort_by_key(items: list, key_fn) -> list:
    """
    Merge sort a list using key_fn to extract the sort key.
    Sort descending (largest first).
    Copy this from your Week 10 work and adapt it.
    """
    # TODO: Implement merge sort using key_fn for comparison
    pass


# ===========================================================================
# REPORT GENERATOR
# ===========================================================================

class ReportGenerator:
    """Generates an HTML report from session data."""

    def generate(self, store: SessionStore, output_file: str = "report.html") -> str:
        """
        Generate an HTML report and write it to output_file.
        Return the output file path.

        The HTML report must include:
        - Proper HTML5 document structure (DOCTYPE, head, body)
        - Semantic tags (header, main, section, footer)
        - A summary table of topics with total time
        - A list of the 10 most recent sessions
        - The generation timestamp

        Use what you learned in Module 2.
        """
        totals = store.get_topic_totals()
        recent = store.recent(10)
        total_mins = sum(s.minutes for s in store.sessions)

        # TODO: Build the HTML string and write to output_file
        # Hint: use an f-string or string concatenation
        # Make sure it validates at validator.w3.org

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Study Report — {datetime.now().strftime('%Y-%m-%d')}</title>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 800px; margin: 2rem auto; padding: 0 1rem; }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ text-align: left; padding: 0.5rem; border-bottom: 1px solid #ddd; }}
    th {{ background: #f5f5f5; }}
    .total {{ font-weight: bold; }}
  </style>
</head>
<body>
  <header>
    <h1>📚 Study Report</h1>
    <p>Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}</p>
  </header>
  <main>
    <section>
      <h2>Topic Summary</h2>
      <!-- TODO: Build table from totals -->
      <p>TODO: render summary table here</p>
    </section>
    <section>
      <h2>Recent Sessions</h2>
      <!-- TODO: Build list from recent sessions -->
      <p>TODO: render recent sessions here</p>
    </section>
  </main>
  <footer>
    <p>Total study time: {_format_minutes(total_mins)}</p>
  </footer>
</body>
</html>"""

        with open(output_file, "w") as f:
            f.write(html)

        return output_file


def _format_minutes(minutes: int) -> str:
    """Convert minutes to human-readable string."""
    if minutes == 0:
        return "0m"
    hours = minutes // 60
    mins = minutes % 60
    if hours and mins:
        return f"{hours}h {mins}m"
    if hours:
        return f"{hours}h"
    return f"{mins}m"


# ===========================================================================
# CLI COMMANDS
# ===========================================================================

def cmd_log(store: SessionStore, args: list[str]) -> None:
    """python tracker.py log <topic> <minutes>"""
    if len(args) < 2:
        print("Usage: python tracker.py log <topic> <minutes>")
        return
    topic = args[0]
    try:
        minutes = int(args[1])
        if minutes <= 0:
            raise ValueError
    except ValueError:
        print("Error: minutes must be a positive integer")
        return

    session = store.log(topic, minutes)
    print(f"✓ Logged {session.formatted_time()} of '{topic}'")


def cmd_summary(store: SessionStore) -> None:
    """python tracker.py summary"""
    totals = store.get_topic_totals()
    if not totals:
        print("No sessions logged yet. Try: python tracker.py log \"Topic\" 30")
        return

    # TODO: Print a formatted table like in the project brief
    print("Study Summary")
    print("=" * 40)
    print(f"{'Topic':<25} {'Total Time':>10}")
    print(f"{'-'*25} {'-'*10}")
    for topic, minutes in totals:
        print(f"{topic:<25} {_format_minutes(minutes):>10}")
    print(f"{'-'*25} {'-'*10}")
    total = sum(m for _, m in totals)
    print(f"{'Total:':<25} {_format_minutes(total):>10}")


def cmd_recent(store: SessionStore, args: list[str]) -> None:
    """python tracker.py recent [n]"""
    n = int(args[0]) if args and args[0].isdigit() else 10
    sessions = store.recent(n)
    if not sessions:
        print("No sessions logged yet.")
        return
    print(f"Last {len(sessions)} sessions:")
    for s in reversed(sessions):
        dt = datetime.fromisoformat(s.timestamp)
        print(f"  {dt.strftime('%Y-%m-%d %H:%M')}  {s.topic:<25} {s.formatted_time()}")


def cmd_undo(store: SessionStore) -> None:
    """python tracker.py undo"""
    removed = store.undo()
    if removed:
        print(f"✓ Removed: {removed.topic} ({removed.formatted_time()}) logged at {removed.timestamp}")
    else:
        print("Nothing to undo.")


def cmd_stats(store: SessionStore, args: list[str]) -> None:
    """python tracker.py stats <topic>"""
    if not args:
        print("Usage: python tracker.py stats <topic>")
        return
    topic = args[0]
    stats = store.get_topic_stats(topic)
    if not stats:
        print(f"No sessions found for topic: '{topic}'")
        return
    print(f"Stats for '{topic}'")
    print(f"  Sessions:    {stats['session_count']}")
    print(f"  Total time:  {_format_minutes(stats['total_minutes'])}")
    print(f"  Average:     {_format_minutes(int(stats['avg_minutes']))}")
    print()
    print("Session history:")
    for s in stats["sessions"]:
        dt = datetime.fromisoformat(s.timestamp)
        print(f"  {dt.strftime('%Y-%m-%d %H:%M')}  {s.formatted_time()}")


def cmd_report(store: SessionStore) -> None:
    """python tracker.py report"""
    gen = ReportGenerator()
    path = gen.generate(store)
    print(f"✓ Report written to {path}")
    print(f"  Open it: open {path}   (macOS)  or  start {path}  (Windows)")


# ===========================================================================
# MAIN
# ===========================================================================

COMMANDS = {
    "log":     (cmd_log,     True),   # True = passes args
    "summary": (cmd_summary, False),
    "recent":  (cmd_recent,  True),
    "undo":    (cmd_undo,    False),
    "stats":   (cmd_stats,   True),
    "report":  (cmd_report,  False),
}

def main():
    store = SessionStore()

    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print("StudyTracker — track your study sessions")
        print()
        print("Commands:")
        print("  log <topic> <minutes>   Log a study session")
        print("  summary                 Show all topics sorted by time")
        print("  recent [n]              Show n most recent sessions (default 10)")
        print("  undo                    Remove the last session")
        print("  stats <topic>           Show stats for one topic")
        print("  report                  Generate HTML report")
        return

    command = sys.argv[1]
    args = sys.argv[2:]
    fn, takes_args = COMMANDS[command]

    if takes_args:
        fn(store, args)
    else:
        fn(store)


if __name__ == "__main__":
    main()
