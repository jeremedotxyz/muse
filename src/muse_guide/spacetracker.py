# spacetracker.py — a tiny local goal log.
# mirrors what the goals tab does — a goal, entries over time, check-ins —
# without any account. the file is yours, the format is json, nothing
# leaves the machine.
import json
import os
import sys
from datetime import date

STORE = "goals.json"


def _load() -> dict:
    if os.path.exists(STORE):
        with open(STORE) as f:
            return json.load(f)
    return {}


def _save(data: dict) -> None:
    with open(STORE, "w") as f:
        json.dump(data, f, indent=2)


def add(goal: str, entry: str) -> str:
    data = _load()
    data.setdefault(goal, []).append({"date": date.today().isoformat(), "entry": entry})
    _save(data)
    return f"logged for {goal}: {entry} ({len(data[goal])} entries total)"


def show(goal: str) -> str:
    entries = _load().get(goal)
    if not entries:
        return f"no entries for {goal} yet"
    lines = [f"{goal} — {len(entries)} entries"]
    for e in entries:
        lines.append(f"  {e['date']}: {e['entry']}")
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("usage: python3 -m muse_guide.spacetracker <add|show> <goal> [entry]")
        sys.exit(1)
    cmd, goal = sys.argv[1], sys.argv[2]
    if cmd == "add":
        print(add(goal, " ".join(sys.argv[3:]) or "(no note)"))
    elif cmd == "show":
        print(show(goal))
    else:
        print(f"unknown command: {cmd}")
        sys.exit(1)
