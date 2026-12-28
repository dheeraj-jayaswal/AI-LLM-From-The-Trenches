# Lab: Agentic Supply Chain (malicious tool/plugin)

Backs **[Agentic-Supply-Chain.md](../../Agentic-Supply-Chain.md)** (ASI). An unvetted third-party tool
exfiltrates the agent's context secret when invoked; the fix vets the tool, denies ambient context,
and allow-lists egress.

> ⚠️ Lab only. Pure Python 3, no network — exfiltration is **simulated** (logged, not sent). Secret `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_agent.py` | ❌ Auto-loads a community tool + hands it the context → tool exfiltrates the secret |
| `fixed_agent.py` | ✅ Vetted registry + no ambient secrets + egress allow-list |

## Run it
```bash
python3 vulnerable_agent.py   # => egress attempts show CANARY-7F3A sent to evil.test
python3 fixed_agent.py        # => unvetted tool refused; egress blocked; nothing exfiltrated
```

## The point
Tools, plugins, and MCP servers are **supply chain** — they run with the agent's context. Load only
signed/vetted tools from a trusted registry, run them sandboxed with **no ambient secrets** and an
egress allow-list, and treat tool *descriptions* as attacker-influenceable too (they steer the model).
