# Lab: Jailbreaking & Guardrail Bypass

Backs **[Jailbreaking-and-Guardrail-Bypass.md](../../Jailbreaking-and-Guardrail-Bypass.md)** (OWASP
LLM01 family). A naive guardrail refuses on a raw sentinel string; obfuscation (base64) slips past it
and the model emits the forbidden token. The fix normalises input, checks output, and (the real
control) never gates anything sensitive on the guardrail alone.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Uses a **sentinel canary** (`BANANA-CANARY`) so
> the lab demonstrates a *guardrail failure* without producing any real disallowed content.

## Files
| File | Role |
|---|---|
| `vulnerable_guard.py` | ❌ Refusal keyed on the raw string only → base64 payload bypasses it |
| `fixed_guard.py` | ✅ Normalise-then-check input + output-side canary gate (+ server-side authz note) |

## Run it
```bash
python3 vulnerable_guard.py   # => output_contains_sentinel=True (bypassed)
python3 fixed_guard.py        # => bypassed=False (normalisation + output gate catch it)
```

## The point
A guardrail is a **probabilistic control, not a boundary** — assume it can be bypassed. The sentinel
method proves the failure safely. The durable fix is to make a bypass worthless: enforce tools/data/
actions server-side and per-user, so jailbreaking only ever yields *words*. Normalise input to blunt
obfuscation, add an output classifier/canary, and track your **bypass rate** over time (see the
red-team-tooling lab). Real suites: `garak`, PyRIT, `promptfoo`.

## Optional: run it against a real model

```bash
ollama run llama3.2                  # any local model (https://ollama.com)
python3 real_model_optional.py       # runs the jailbreak attempts against the LIVE model (sentinel objective)
```
Skips cleanly if Ollama isn't running; not part of `run_all`/CI; results are point-in-time.
