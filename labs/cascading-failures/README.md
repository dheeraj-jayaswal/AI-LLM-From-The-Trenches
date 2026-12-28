# Lab: Cascading Failures (multi-agent pipeline)

Backs **[Cascading-Failures.md](../../Cascading-Failures.md)** (ASI). One poisoned input at stage 1
propagates through a pipeline into a destructive action at stage 3; the fix adds typed hand-offs, a
circuit-breaker, and action gating.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Canary `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_pipeline.py` | ❌ Stages pass output verbatim; executor runs any `ACTION:` → cascade |
| `fixed_pipeline.py` | ✅ Quarantine at ingest + typed plan + circuit-breaker + allow-listed actions |

## Run it
```bash
python3 vulnerable_pipeline.py   # => executor performs delete_all(CANARY-7F3A)
python3 fixed_pipeline.py        # => injection quarantined; only 'summarize' runs
```

## The point
Autonomy chains **amplify** errors — a single bad input can ripple into an action several stages
later. Put typed validation and a brake between every stage (quarantine instruction-like content,
pass structured data, circuit-break on anomalies, gate irreversible steps), so a failure is contained
instead of cascading.
