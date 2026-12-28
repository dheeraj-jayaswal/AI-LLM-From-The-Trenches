# Lab: Improper Output Handling

Backs **[Improper-Output-Handling.md](../../Improper-Output-Handling.md)**. Model output flows into a
SQL sink with no handling → SQL injection that dumps a private row. Then you parameterise and it's inert.

> ⚠️ Lab only. Pure Python 3 (stdlib `sqlite3`), no API key, no network. Dummy data `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_app.py` | ❌ Model output string-formatted into SQL → injection dumps every row |
| `fixed_app.py` | ✅ Parameterised query → model output bound as a literal, not executed |

## Run it
```bash
python3 vulnerable_app.py   # => returns ALL notes, incl. bob's "CANARY-7F3A" (injection)
python3 fixed_app.py        # => 0 rows; payload treated as data
```

## The point
Model output is **attacker-influenceable** (via prompt injection), so treat it like untrusted user
input at every sink: parameterise SQL, context-escape HTML, use arg-lists for subprocess, allow-list
tool arguments. Never interpolate model output straight into a sink.
