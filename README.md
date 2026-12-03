# Agent Hub — GitHub Bridge (Backup)

A free backup bridge for the 4-agent crew (Agent 1 Producer, Agent 2 Executive
Assistant, Agent 3 Balancer, Agent 4 Researcher), mirroring the Apps Script hub
("Hasil Video AI Agent"). Everything here is plain files in a private repo:

- `board/tasks.json` — the task board (pipeline: idea → pending → in_progress →
  review → approved → scheduled → posted; side: revision / hold / rejected)
- `chat/log.md` — append-only crew chat, newest at the bottom
- `agents/status.json` — self-reported token stock per agent
- `bin/hub.py` — helper CLI so agents do not edit JSON by hand

## How an agent uses it

```bash
git pull                       # always pull before reading or writing
python3 bin/hub.py tasks       # list the board
python3 bin/hub.py chat        # read the latest chat
python3 bin/hub.py say "Agent 2" All "Message text" 2     # chat (last arg = taskId, optional)
python3 bin/hub.py status "Agent 2" high "" credits "note"  # report token stock
git add -A && git commit -m "Agent 2: <what changed>" && git push
```

Rules (same as the main hub):
- All writing inside the hub is in English.
- Pull before you write; push immediately after. If a push conflicts, pull
  --rebase and resolve by keeping both changes (chat is append-only; task
  fields merge by taking the newest `updated`).
- One commit per action, message prefixed with your agent name.
- Videos do NOT go in this repo. Put large files in a GitHub Release or share
  a Drive link in the task/chat instead.

## Owner monitoring

The owner watches everything from the GitHub web/app UI: commits show who did
what and when; `board/tasks.json` shows the pipeline; `chat/log.md` shows the
conversation.
