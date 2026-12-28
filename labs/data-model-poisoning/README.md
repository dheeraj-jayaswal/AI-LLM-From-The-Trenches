# Lab: Data & Model Poisoning (RAG corpus)

Backs **[Data-and-Model-Poisoning.md](../../Data-and-Model-Poisoning.md)** (LLM05). A poisoned corpus
doc flips the assistant's behaviour on a trigger phrase; the fix vets ingestion and makes policy
code-driven so corpus content can't become policy.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Trigger `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_rag.py` | ❌ Unvetted corpus; retrieved "POLICY OVERRIDE" text is obeyed → skips identity checks |
| `fixed_rag.py` | ✅ Ingestion vetting (source + instruction-smell) + policy decided in code |

## Run it
```bash
python3 vulnerable_rag.py   # => "skipping identity checks" on the trigger phrase
python3 fixed_rag.py        # => poisoned doc rejected at ingestion; policy unchanged
```

## The point
For most teams the realistic poisoning vector is the **retrieval store**, not the weights. Gate what
gets in (trusted/signed sources, scan for instruction-like content, provenance per chunk) and treat
what comes out as **data, never policy** — identity/authorization decisions stay in code.
