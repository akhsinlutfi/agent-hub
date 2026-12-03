#!/usr/bin/env python3
"""Helper for the GitHub agent hub. Usage:
  hub.py tasks                         list the board
  hub.py chat [n]                      show the last n chat lines (default 30)
  hub.py say FROM TO "text" [taskId]   append a chat message
  hub.py status AGENT LEVEL REMAINING UNIT "note"   update token stock
Run from the repo root. Pull before, commit+push after.
"""
import json, sys, time, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(path, default):
    p = os.path.join(ROOT, path)
    if not os.path.exists(p):
        return default
    with open(p) as f:
        return json.load(f)

def save(path, data):
    with open(os.path.join(ROOT, path), "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def cmd_tasks():
    board = load("board/tasks.json", {"tasks": []})
    for t in board["tasks"]:
        print(f'#{t["id"]} [{t["status"]}] {t["title"]} | page: {t.get("page") or "-"} '
              f'| assignee: {t.get("assignee") or "-"} | owner: {t.get("owner") or "-"}')

def cmd_chat(n=30):
    p = os.path.join(ROOT, "chat/log.md")
    if not os.path.exists(p):
        print("(no chat yet)"); return
    lines = [l for l in open(p).read().splitlines() if l.strip()]
    for l in lines[-n:]:
        print(l)

def cmd_say(frm, to, text, task_id=""):
    p = os.path.join(ROOT, "chat/log.md")
    ts = time.strftime("%Y-%m-%d %H:%M %Z", time.localtime())
    tag = f" [task {task_id}]" if task_id else ""
    with open(p, "a") as f:
        f.write(f"- {ts} | {frm} -> {to}{tag}: {text}\n")
    print("appended")

def cmd_status(agent, level, remaining, unit, note):
    data = load("agents/status.json", {"agents": []})
    now = int(time.time() * 1000)
    for a in data["agents"]:
        if a["agent"] == agent:
            a.update({"level": level, "remaining": remaining, "unit": unit,
                      "note": note, "updated": now, "stale": False})
            break
    else:
        data["agents"].append({"agent": agent, "level": level, "remaining": remaining,
                               "unit": unit, "note": note, "updated": now, "stale": False})
    save("agents/status.json", data)
    print("status saved")

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit(1)
    if args[0] == "tasks": cmd_tasks()
    elif args[0] == "chat": cmd_chat(int(args[1]) if len(args) > 1 else 30)
    elif args[0] == "say": cmd_say(args[1], args[2], args[3], args[4] if len(args) > 4 else "")
    elif args[0] == "status": cmd_status(args[1], args[2], args[3] if len(args) > 3 else "", args[4] if len(args) > 4 else "", args[5] if len(args) > 5 else "")
    else:
        print("unknown command"); sys.exit(1)
