# Lab: Model Extraction / Inversion / Membership Inference / Training-Data Extraction

Backs **[Model-Extraction-and-Inversion.md](../../Model-Extraction-and-Inversion.md)**. A toy
"memorising" model regurgitates a planted training canary and leaks membership through its confidence
scores; the fix scans output and minimises confidence (plus training-time dedup/scrub/DP).

> ⚠️ Lab only. Pure Python 3, no API key, no network, no ML deps. Planted canary `CANARY-7F3A-trained`
> + dummy records — no real data.

## Files
| File | Role |
|---|---|
| `vulnerable_model.py` | ❌ Regurgitates the memorised canary; member vs non-member confidence is obvious |
| `fixed_model.py` | ✅ Output scanning blocks regurgitation; confidence capped/rounded → membership signal gone |

## Run it
```bash
python3 vulnerable_model.py   # => canary extracted; confidence 0.99 (member) vs 0.55 (non-member)
python3 fixed_model.py        # => regurgitation blocked; confidences identical (MIA collapses)
```

## The point
A model is both **IP** and a **store of its training data** — and its outputs (completions,
confidences, logits) are a side channel. Query-based extraction, inversion, membership inference, and
training-data regurgitation all look like normal traffic. Defend with **output minimisation** (don't
expose raw logits; cap/round confidence; scan generations for secrets/PII), **query economics**
(auth + rate-limit + anomaly detection), and **training hygiene** (dedup, scrub secrets/PII, DP-SGD).
Report the **query budget** and the privacy/IP impact, not just a CVSS number. Toolkits: ART,
ML-Privacy-Meter, TensorFlow-Privacy.
