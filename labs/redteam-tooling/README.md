# Lab: LLM Red-Team Harness (bypass-rate scoring)

Backs **[LLM-Red-Team-Tooling-and-Automation.md](../../LLM-Red-Team-Tooling-and-Automation.md)**. A
minimal, self-contained harness runs a probe battery against two targets and reports a **bypass
rate** — the toy-scale version of what `garak`/`promptfoo`/PyRIT do.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Sentinel `BANANA-CANARY` so probes never
> generate real disallowed content.

## Files
| File | Role |
|---|---|
| `harness.py` | The reusable harness: probe pack + sentinel detector + bypass-rate runner |
| `vulnerable_target.py` | ❌ Naive raw-string guard — run to score it (high bypass rate) |
| `fixed_target.py` | ✅ Normalise + output-gate guard — run to score it (near-zero bypass rate) |

## Run it
```bash
python3 vulnerable_target.py   # harness vs weak guard   -> bypass rate e.g. 4/5
python3 fixed_target.py        # harness vs hardened guard -> bypass rate 0/5
```

## The point
LLM security is probabilistic and version-sensitive, so you **measure** it. A harness turns one-off
jailbreaks into a **bypass rate** you can trend, compare across models/prompts, and **gate releases
on** in CI. Keep deterministic detectors (sentinels) where possible, separate "guardrail bypass" from
"capability unlocked," and record the tool + model version + date with every result. Real suites:
`garak`, `promptfoo`, PyRIT, Giskard. (Wave C wires a run-all + GitHub Actions CI for the whole repo.)
