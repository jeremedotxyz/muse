# morning.py — the morning briefing builder.
# reads a json file of overnight items and today's tasks and prints a short
# briefing: anything that needs a reply, anything at risk of slipping, and
# the first three tasks. a briefing is a filter, not a dump — if it's longer
# than a screen, the filter is wrong.
# tasks.json shape: {"overnight": [{"from": "...", "subject": "...",
#   "needs_reply": true}], "today": [{"task": "...", "due": "...",
#   "at_risk": false}]}
import json
import sys


def build_briefing(data: dict) -> str:
    lines = ["morning briefing"]
    needs_reply = [i for i in data.get("overnight", []) if i.get("needs_reply")]
    if needs_reply:
        lines.append("\nneeds a reply:")
        for item in needs_reply:
            lines.append(f"  - {item.get('from', '?')}: {item.get('subject', '')}")
    at_risk = [t for t in data.get("today", []) if t.get("at_risk")]
    if at_risk:
        lines.append("\nat risk of slipping:")
        for task in at_risk:
            lines.append(f"  - {task.get('task', '')} (due {task.get('due', '?')})")
    lines.append("\nfirst three tasks:")
    for task in data.get("today", [])[:3]:
        lines.append(f"  - {task.get('task', '')}")
    return "\n".join(lines)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "tasks.json"
    with open(path) as f:
        print(build_briefing(json.load(f)))
