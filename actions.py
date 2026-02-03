import csv
from itertools import groupby

with open("events.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

total_events = len(rows)

users_events = {}

rows_sorted = sorted(rows, key=lambda r: r["user"])
for user, group in groupby(rows_sorted, key=lambda r: r["user"]):
    users_events[user] = len(list(group))

actions_summary = {}

rows_sorted = sorted(rows, key=lambda r: r["action"])
for action, group in groupby(rows_sorted, key=lambda r: r["action"]):
    actions_summary[action] = len(list(group))

sessions_info = {}

rows_sorted = sorted(rows, key=lambda r: (r["user"], r["date"], r["time"]))
for user, group in groupby(rows_sorted, key=lambda r: r["user"]):
    session_open = False
    completed = 0
    incomplete = 0

    for row in group:
        action = row["action"]

        if action == "login" and not session_open:
            session_open = True

        elif action == "logout" and session_open:
            completed += 1
            session_open = False

    if session_open:
        incomplete = 1

    sessions_info[user] = (completed, incomplete)

top_users = sorted(
    users_events.items(),
    key=lambda x: x[1],
    reverse=True
)

print("===== REPORT =====\n")

print(f"Total events: {total_events}\n")

print("Users activity:")
for user, events in users_events.items():
    completed, incomplete = sessions_info.get(user, (0, 0))
    total_sessions = completed + incomplete
    print(
        f"- {user}: {events} events "
        f"({total_sessions} sessions: "
        f"{completed} completed, {incomplete} incomplete)"
    )

print("\nActions summary:")
for action, count in actions_summary.items():
    print(f"- {action}: {count}")

print("\nTop users:")
for i, (user, count) in enumerate(top_users, start=1):
    print(f"{i}. {user} — {count} events")
