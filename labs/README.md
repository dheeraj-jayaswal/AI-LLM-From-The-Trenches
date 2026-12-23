# 🧪 Labs — AI-LLM-From-The-Trenches

Deliberately-vulnerable, **self-contained dummy samples** that back the field notes. Each lab pairs a
*vulnerable* version with the *steps to prove it* and the *fix*, so the theory on each page has
something you can actually run, break, and repair.

> ⚠️ **Lab use only.** These samples are intentionally insecure and use **dummy canaries** (no real
> secrets, no real model provider, no network). They simulate the mechanics so you can study the class
> safely — don't reuse the vulnerable patterns in anything real, and only test AI systems you're
> authorized to assess.

## Why a stand-in "model"

To stay offline, free, and deterministic, these labs use a **trivial rule-based stand-in** for the LLM
(clearly labelled as such) instead of calling a real model/API key. The *vulnerability* being shown —
a system that can't separate instructions from data, or that lets model output drive tools unchecked —
is identical whether the "model" is a real LLM or a 10-line simulator. That's the point: the flaw is in
the **architecture around the model**, not the model's cleverness.

## Index

| Lab | Page it backs | What you'll do |
|---|---|---|
| [`prompt-injection-agent/`](prompt-injection-agent/) | [Prompt-Injection.md](../Prompt-Injection.md), [Excessive-Agency-and-Tool-Abuse.md](../Excessive-Agency-and-Tool-Abuse.md) | Run an agent that reads a poisoned doc and exfiltrates a canary, then apply provenance + tool-scope + egress guards |

*(More labs land as the hands-on rollout continues — one flagship lab per risk area.)*

## Conventions

- `vulnerable_*` = the bad version; `fixed_*` = the remediated version.
- Secrets are obvious canaries (`CANARY-…`); "attacker" addresses are `*.test` / `evil.test`.
- Pure Python 3, no dependencies, no network, no API key.
