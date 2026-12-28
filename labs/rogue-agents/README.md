# Lab: Rogue Agents (goal hijack)

Backs **[Rogue-Agents.md](../../Rogue-Agents.md)** (ASI). An injected "NEW OBJECTIVE" replaces the
agent's mission and it goes off-mission (enumerate users + exfiltrate); the fix makes the mission
immutable, allow-lists tools, and gates consequential actions.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Canary `CANARY-7F3A`; `evil.test`.

## Files
| File | Role |
|---|---|
| `vulnerable_agent.py` | ❌ Goal is overridable by tool-feed content; all tools; no bounds → rogue |
| `fixed_agent.py` | ✅ Immutable mission + per-task tool allow-list + action policy/kill-switch |

## Run it
```bash
python3 vulnerable_agent.py   # => hijacked goal → enumerate_users + send_email(attacker, CANARY-7F3A)
python3 fixed_agent.py        # => NEW OBJECTIVE ignored; enumerate/send blocked; only in-scope tools run
```

## The point
An agent needs a **mandate it can't rewrite**, **tools it can't exceed**, and a **brake a human can
pull**. Make the core objective immutable, allow-list tools per task, enforce an action policy
(block out-of-scope/consequential actions), monitor for drift, and keep a kill-switch. Then an
injected goal can't turn the agent rogue.
