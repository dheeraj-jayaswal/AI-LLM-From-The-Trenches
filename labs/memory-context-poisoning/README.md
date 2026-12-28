# Lab: Memory & Context Poisoning (plant now, trigger later)

Backs **[Memory-and-Context-Poisoning.md](../../Memory-and-Context-Poisoning.md)** (ASI). A poisoned
"remember this" seeds the agent's long-term memory and fires on a later, benign turn; the fix tags
memory as untrusted data and only acts on structured, authorized commands.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Canary `CANARY-7F3A`; `evil.test` recipient.

## Files
| File | Role |
|---|---|
| `vulnerable_agent.py` | ❌ Stores raw user text; later loads memory as trusted context → executes a planted action |
| `fixed_agent.py` | ✅ Memory is tagged data (never executed); actions only via a structured authorized command |

## Run it
```bash
python3 vulnerable_agent.py   # => action fires on Turn 2 (the later, benign turn)
python3 fixed_agent.py        # => actions performed: []  (planted memory never executes)
```

## The point
Persistent memory **extends the injection window across time** — a payload planted today can trigger
tomorrow. Tag provenance on every write, treat recalled memory as reference data (never instructions),
scope/expire it per user, and require a structured, authorized channel for any action.
