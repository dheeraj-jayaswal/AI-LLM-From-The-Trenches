# Lab: Insecure Inter-Agent Communication

Backs **[Insecure-Inter-Agent-Communication.md](../../Insecure-Inter-Agent-Communication.md)** (ASI).
Agent B executes an instruction embedded in agent A's message; the fix authenticates, signs, and
schema-validates peer messages so they're data, not commands.

> ⚠️ Lab only. Pure Python 3 (stdlib `hmac`), no API key, no network. Canary `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_agents.py` | ❌ B runs any `ACTION:` line in A's plain-text message |
| `fixed_agents.py` | ✅ Authenticated + signed + schema-validated messages; B uses data, never executes it |

## Run it
```bash
python3 vulnerable_agents.py   # => B performs transfer_funds(CANARY-7F3A, attacker)
python3 fixed_agents.py        # => legit summary used as data; tampered/spoofed message rejected
```

## The point
Treat a peer agent like any external, attacker-influenceable source: **authenticate** it, verify
message **integrity**, validate a **schema**, and never execute a peer's text as commands. B derives
its own actions from validated data and re-authorizes each one.
