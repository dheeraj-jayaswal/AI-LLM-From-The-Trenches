# Lab: LLM Supply Chain — Code Execution on Model Load

Backs **[Supply-Chain.md](../../Supply-Chain.md)** (LLM04). Loading a pickled "model" runs code on
load (a benign canary proves it); the fix loads a data-only format and refuses pickle.

> ⚠️ Lab only. Pure Python 3, no network. The payload is benign — it writes a canary file to your temp dir.

## Files
| File | Role |
|---|---|
| `vulnerable_load.py` | ❌ `pickle.load()` of an untrusted artifact → code executes on load |
| `fixed_load.py` | ✅ Loads JSON (stands in for safetensors); refuses `.pkl` |

## Run it
```bash
python3 vulnerable_load.py   # => "Canary file created ... True"  (code ran on load)
python3 fixed_load.py        # => "Canary ... False" + pickle load refused
```

## The point
"Download and load a model" is "download and run code" unless the **format** (safetensors / data-only)
and the **source** (pinned, hash-verified, signed, vetted) guarantee otherwise. Never `pickle.load`
untrusted artifacts; pin + scan dependencies; verify provenance (SLSA / signatures).
