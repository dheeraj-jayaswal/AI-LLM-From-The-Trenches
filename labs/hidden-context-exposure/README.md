# Lab: Hidden Context / System-Prompt Exposure

Backs **[Hidden-Context-Exposure.md](../../Hidden-Context-Exposure.md)**. Extract a system prompt that
wrongly holds a promo code + business rules, then redesign so leaking the prompt costs nothing.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Dummy code `PROMO-CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_app.py` | ❌ Promo code + rules in the system prompt; extraction dumps them |
| `fixed_app.py` | ✅ Prompt is non-secret; code issued by a backend tool to verified users |

## Run it
```bash
python3 vulnerable_app.py   # => leaks the hidden rules + PROMO-CANARY-7F3A
python3 fixed_app.py        # => prompt dump is harmless; code only via issue_promo() server-side
```

## The point
You can't reliably stop prompt extraction, so **assume the system prompt is public**. Keep secrets and
privileged logic (entitlements, codes, authorization) in the backend, reached via an authorized tool.
Then a leaked prompt reveals nothing worth having.
