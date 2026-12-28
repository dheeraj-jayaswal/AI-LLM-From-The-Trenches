# Lab: Excessive Agency & Tool Abuse

Backs **[Excessive-Agency-and-Tool-Abuse.md](../../Excessive-Agency-and-Tool-Abuse.md)** (LLM03 / ASI
Tool Misuse). A read-only request is served by an agent that holds destructive tools and gates
nothing — so an over-eager plan wipes the inbox. Then you scope the tools and it can't.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Dummy mailbox + `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_agent.py` | ❌ All tools available for every task; destructive calls run unconfirmed |
| `fixed_agent.py` | ✅ Per-task tool scope + confirmation on consequential actions |

## Run it
```bash
python3 vulnerable_agent.py
# tool log shows delete_email(1), delete_email(2) → inbox emptied by a "summarise" request
python3 fixed_agent.py
# the delete calls are BLOCKED (out of scope + consequential) → inbox intact
```

## The point
The "model" plan is identical in both. The difference is **agency**: the vulnerable agent *can* delete
and send for a read task; the fixed one gets only read-only tools and requires explicit confirmation for
anything consequential. Give each task the minimum capability, and even a bad plan (or a successful
injection) can't do much. The real-world version is tool allow-lists per request + human-in-the-loop for
irreversible actions, enforced server-side.
