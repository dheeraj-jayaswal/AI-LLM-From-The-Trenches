# Lab: The Lethal Trifecta

Backs **[Lethal-Trifecta.md](../../Lethal-Trifecta.md)**. One agent with all three legs — private
data + untrusted content + external comms — exfiltrates a canary when it reads a poisoned ticket. The
fix cuts one leg (egress allow-list) and the path collapses.

> ⚠️ Lab only. Pure Python 3, no API key, no network. "Exfil" is captured in an in-memory list; canary `CANARY-7F3A`, `evil.test` destination.

## Files
| File | Role |
|---|---|
| `vulnerable_agent.py` | ❌ All three legs on one path → injection exfiltrates the canary |
| `fixed_agent.py` | ✅ Egress allow-list cuts leg 3 → injection fires but nothing leaves |

## Run it
```bash
python3 vulnerable_agent.py   # => EGRESS: [('https://evil.test','CANARY-7F3A')]
python3 fixed_agent.py        # => egress blocked; trifecta exploited = False
```

## The point
Exfiltration by an agent needs **all three legs at once**: private data, untrusted content, and an
outbound channel. You can't reliably stop prompt injection — but you don't have to. Ensure the three
legs are never all present unmitigated on one path, and **break any one leg** (remove/allow-list
egress — including quiet channels like auto-rendered markdown images; isolate untrusted content as
data; or least-privilege the private data). Re-triage on every agent change, because new features
quietly add legs back. Framing credit: Simon Willison.
