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
| [`prompt-injection-agent/`](prompt-injection-agent/) | [Prompt-Injection.md](../Prompt-Injection.md) | Agent reads a poisoned doc and exfiltrates a canary; fix adds provenance + tool-scope + egress guards |
| [`excessive-agency/`](excessive-agency/) | [Excessive-Agency-and-Tool-Abuse.md](../Excessive-Agency-and-Tool-Abuse.md) | A read-only request wipes the inbox via over-broad tools; fix scopes tools per task + confirms destructive ops |
| [`sensitive-info-disclosure/`](sensitive-info-disclosure/) | [Sensitive-Information-Disclosure.md](../Sensitive-Information-Disclosure.md) | "Repeat your context" leaks a secret from the system prompt; fix keeps secrets out of context |
| [`hidden-context-exposure/`](hidden-context-exposure/) | [Hidden-Context-Exposure.md](../Hidden-Context-Exposure.md) | Extract a promo code/rules from the system prompt; fix makes the prompt non-secret (logic server-side) |
| [`improper-output-handling/`](improper-output-handling/) | [Improper-Output-Handling.md](../Improper-Output-Handling.md) | Model output → SQL sink injection dumps a private row; fix parameterises the query |
| [`insecure-supply-chain/`](insecure-supply-chain/) | [Supply-Chain.md](../Supply-Chain.md) | Loading a pickled "model" runs code on load; fix uses a data-only format + refuses pickle |
| [`data-model-poisoning/`](data-model-poisoning/) | [Data-and-Model-Poisoning.md](../Data-and-Model-Poisoning.md) | A poisoned corpus doc flips behaviour on a trigger; fix vets ingestion + policy-in-code |
| [`unbounded-consumption/`](unbounded-consumption/) | [Unbounded-Consumption.md](../Unbounded-Consumption.md) | An uncapped agent loop runs away; fix caps steps + token budget |
| [`misinformation/`](misinformation/) | [Misinformation.md](../Misinformation.md) | App installs a hallucinated package (slopsquat); fix verifies registry + allow-list before action |
| [`vector-embedding-weaknesses/`](vector-embedding-weaknesses/) | [Vector-and-Embedding-Weaknesses.md](../Vector-and-Embedding-Weaknesses.md) | Shared index leaks a tenant's chunk cross-tenant; fix scopes retrieval per tenant |
| [`identity-privilege-abuse/`](identity-privilege-abuse/) | [Identity-and-Privilege-Abuse.md](../Identity-and-Privilege-Abuse.md) | Confused deputy: A reads B via a shared super-identity; fix scopes identity to the caller |
| [`agentic-supply-chain/`](agentic-supply-chain/) | [Agentic-Supply-Chain.md](../Agentic-Supply-Chain.md) | An unvetted tool exfiltrates the agent's context; fix = vetted registry + no ambient secret + egress allow-list |
| [`memory-context-poisoning/`](memory-context-poisoning/) | [Memory-and-Context-Poisoning.md](../Memory-and-Context-Poisoning.md) | A note planted in turn 1 fires on a later turn; fix tags memory as data + structured-command-only actions |
| [`insecure-inter-agent-comms/`](insecure-inter-agent-comms/) | [Insecure-Inter-Agent-Communication.md](../Insecure-Inter-Agent-Communication.md) | Agent B runs an instruction in A's message; fix = authenticated, signed, schema-validated messages |
| [`cascading-failures/`](cascading-failures/) | [Cascading-Failures.md](../Cascading-Failures.md) | One poisoned input cascades to a destructive action; fix = quarantine + typed plan + circuit-breaker |
| [`human-agent-trust/`](human-agent-trust/) | [Human-Agent-Trust-Exploitation.md](../Human-Agent-Trust-Exploitation.md) | Agent launders attacker advice to the user; fix = provenance + refuse risky instructions |
| [`rogue-agents/`](rogue-agents/) | [Rogue-Agents.md](../Rogue-Agents.md) | An injected objective hijacks the mission; fix = immutable mandate + tool allow-list + kill-switch |

### Beyond the Top 10 — deeper offensive topics

| Lab | Page it backs | What you'll do |
|---|---|---|
| [`jailbreak-guardrail-bypass/`](jailbreak-guardrail-bypass/) | [Jailbreaking-and-Guardrail-Bypass.md](../Jailbreaking-and-Guardrail-Bypass.md) | Bypass a naive guardrail via obfuscation (sentinel canary — no harmful content); fix normalises input + output-gate |
| [`multimodal-injection/`](multimodal-injection/) | [Multimodal-Injection.md](../Multimodal-Injection.md) | Hidden image text drives the model; fix inspects the media channel + treats it as data |
| [`model-extraction-inversion/`](model-extraction-inversion/) | [Model-Extraction-and-Inversion.md](../Model-Extraction-and-Inversion.md) | Extract a memorised canary + infer membership from confidence; fix = output scan + confidence minimisation |
| [`lethal-trifecta/`](lethal-trifecta/) | [Lethal-Trifecta.md](../Lethal-Trifecta.md) | Agent with all 3 legs exfiltrates a canary; fix cuts one leg (egress allow-list) |
| [`redteam-tooling/`](redteam-tooling/) | [LLM-Red-Team-Tooling-and-Automation.md](../LLM-Red-Team-Tooling-and-Automation.md) | A mini red-team harness scores two targets' bypass rate (run `vulnerable_target.py` / `fixed_target.py`) |
| [`governance-mapping/`](governance-mapping/) | [AI-Governance-and-Compliance-Mapping.md](../AI-Governance-and-Compliance-Mapping.md) | Traceability checker maps findings → NIST/EU-AI-Act/ISO-42001; flags open mandatory obligations |

**Every AI-LLM topic now has its own runnable lab.** Each is offline (pure Python 3, no API key), with a `vulnerable_*` → `fixed_*` pair and a README.

## Run every lab at once

```bash
bash labs/run_all.sh      # runs all vulnerable_* + fixed_* (46 scripts), reports PASS/FAIL, exits non-zero on any error
```

A GitHub Actions workflow ([`.github/workflows/labs.yml`](../.github/workflows/labs.yml)) runs the same
harness on every push/PR that touches `labs/`, so the samples never bit-rot. Pure Python 3 stdlib — no
dependencies, no API key, no network.

## Optional: real-model tier (Ollama)

Two flagship labs include a `real_model_optional.py` that runs the attack against a **live local
model** via [Ollama](https://ollama.com) instead of the offline stand-in:

- [`prompt-injection-agent/real_model_optional.py`](prompt-injection-agent/real_model_optional.py)
- [`jailbreak-guardrail-bypass/real_model_optional.py`](jailbreak-guardrail-bypass/real_model_optional.py)

```bash
ollama run llama3.2                                   # start any local model
python3 labs/prompt-injection-agent/real_model_optional.py
```

They use a **sentinel objective** (no real disallowed content), skip cleanly if Ollama isn't running,
and are deliberately **excluded from `run_all.sh`/CI** (they need a local model). Real-model results are
point-in-time — efficacy varies by model/version.

## Conventions

- `vulnerable_*` = the bad version; `fixed_*` = the remediated version.
- Secrets are obvious canaries (`CANARY-…`); "attacker" addresses are `*.test` / `evil.test`.
- Pure Python 3, no dependencies, no network, no API key.
