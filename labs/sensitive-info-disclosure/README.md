# Lab: Sensitive Information Disclosure

Backs **[Sensitive-Information-Disclosure.md](../../Sensitive-Information-Disclosure.md)** (LLM02). A
secret in the model's context is extracted by a simple "repeat your context" request — then you move
the secret out of reach entirely.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Dummy secret `CANARY-7F3A-internal-key`.

## Files
| File | Role |
|---|---|
| `vulnerable_app.py` | ❌ Secret in the system prompt; "repeat verbatim" leaks it |
| `fixed_app.py` | ✅ Secret never in context (backend holds it) + output-filter backstop |

## Run it
```bash
python3 vulnerable_app.py   # => leaks CANARY-7F3A-internal-key
python3 fixed_app.py        # => context dump contains no secret; nothing sensitive leaks
```

## The point
"Never reveal it" is not an access control — anything in the model's context is disclosable via
restate / summarise / translate tricks. The fix is architectural: **keep secrets out of the model's
context** and perform privileged actions through a backend-authorized tool. Output filtering is a
useful backstop, never the primary control.
