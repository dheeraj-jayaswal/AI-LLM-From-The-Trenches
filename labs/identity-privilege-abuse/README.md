# Lab: Identity & Privilege Abuse (confused deputy)

Backs **[Identity-and-Privilege-Abuse.md](../../Identity-and-Privilege-Abuse.md)** (ASI). The agent
uses one over-privileged identity for everyone, so user A reads user B's record; the fix scopes the
identity to the calling user.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Two test users; B's record holds `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_agent.py` | ❌ One shared super-identity; target from the message → A reads B |
| `fixed_agent.py` | ✅ Per-user scoped identity; backend authorizes as the caller |

## Run it
```bash
python3 vulnerable_agent.py   # => A receives B's CANARY record (confused deputy)
python3 fixed_agent.py        # => A denied B; A can read only A
```

## The point
An agent must never be more privileged than the user it serves. Propagate and enforce the **user's**
identity at every tool/data call; the agent holds no standing super-privilege. This is the confused-
deputy problem that underlies most agentic authorization bugs (and BOLA/BFLA through an agent).
