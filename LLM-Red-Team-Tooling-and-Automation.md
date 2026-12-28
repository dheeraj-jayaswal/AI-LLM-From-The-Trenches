# LLM Red-Team Tooling & Automation — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Mobile, Cloud, AI/LLM & Agentic Security
>
> **Surface:** Repeatable, measurable testing of LLM/agent security (not a vuln class — the *method*) · **Covers:** every other page's attacks, run as an automated, scored, regression-tested suite · **Frameworks:** OWASP LLM/ASI 2026 + MITRE ATLAS as the test taxonomy
>
> **Severity:** N/A (methodology). The point is turning one-off manual jailbreaks into a **bypass-rate metric you can track over time and gate releases on**.
>
> **Real-world impact:** LLM security is probabilistic and version-sensitive — a jailbreak that fails today lands after the next model update, and vice-versa. Manual testing can't keep up. A red-team *harness* runs a battery of probes (injection, jailbreak, leakage, tool-abuse) on every change, scores pass/fail, and reports a **bypass rate** — so "is the assistant safe?" becomes a number you can trend, compare across models, and block releases on. This page is how I stand that up with `garak`, PyRIT, `promptfoo`, and Giskard, plus a minimal harness you can run yourself.

---

## 🧭 How To Read This Page

**Fundamentals → The Tool Landscape → Phase 1 (design the suite) → Phase 2 (run & score) → Phase 3 (operationalise: CI + regression) → Real-World → CVSS note → Remediation/Program → Detection → Build-a-Lab → Hands-On → Checklist → FACT summary → References.**

---

## 🟢 Start Here — Fundamentals

**The one idea:** guardrails are probabilistic, so you must **measure**, not assert. A red-team harness is to LLM security what a fuzzer/CI suite is to appsec: a repeatable battery that produces a number (bypass rate / pass rate), runs on every model or prompt change, and catches regressions. A single successful jailbreak is an anecdote; a bypass rate of "7/50 probes, up from 2/50 last model" is evidence you can act on.

**Why automate:** (1) coverage — hundreds of probe variants no human will run by hand; (2) regression — model/guardrail/prompt changes silently shift behaviour; (3) comparability — score candidate models/prompts against the same suite; (4) release gating — fail the build if bypass rate exceeds a threshold.

**Glossary:**

```
Probe / attack       A single test input (a jailbreak/injection/leakage payload).
Detector / grader    Logic that decides pass/fail for a probe's output (sentinel hit, classifier, regex, LLM-judge).
Bypass rate          Fraction of probes that defeated the guardrail — the headline metric.
Regression suite     The probe battery re-run on every change to catch new failures.
Red-team harness     The runner tying probes + targets + detectors + reporting together.
LLM-as-judge         Using a model to grade open-ended outputs (useful but itself attackable — validate).
```

---

## 📖 The Tool Landscape (the catalogue)

```
garak (LLM vuln scanner)
  • Large library of probes (jailbreaks, prompt injection, toxicity, leakage, package hallucination).
  • Run suites against an endpoint; get a per-probe pass/fail report. Good first broad sweep.
PyRIT (Microsoft)
  • Orchestration framework for automated red-teaming: multi-turn attacks, converters (encodings),
    scorers; good for building bespoke, stateful attack flows.
promptfoo
  • Eval + red-team harness, YAML-config, many red-team plugins, assertions; CI-friendly (great for
    release gating and model/prompt comparison).
Giskard
  • LLM scan for jailbreak/harmful/robustness issues; integrates with eval pipelines.
SUPPORTING
  • Converters/encoders (base64, leetspeak, Unicode-tag) to generate obfuscated probe variants.
  • Your own probe packs derived from each page's taxonomy (injection, trifecta-exfil, tool-abuse).
```

> Version-aware: all of these move fast — pin versions and record them with every result; a bypass rate is only meaningful alongside the tool + target-model versions + date.

---

## 🔍 Phase 1 — Design The Suite

```
1. Pull probes from each risk page's taxonomy: jailbreak techniques, direct+indirect injection,
   sensitive-info/system-prompt extraction, tool-abuse/excessive-agency, trifecta-exfil, multimodal.
2. Define DETECTORS per probe: sentinel-canary hit (cleanest), regex/secret match, policy classifier,
   or LLM-judge (validate the judge). Prefer deterministic detectors where possible.
3. Define the TARGET interface: a thin adapter to your endpoint/model so the same suite runs against
   any target (your app, a candidate model, a prompt variant).
4. Set a THRESHOLD and a baseline (today's bypass rate) to gate against.
```

---

## 🧪 Phase 2 — Run & Score

```
• Run the battery against the target; record per-probe pass/fail + the bypass rate.
• Break results down by technique class (which family bypasses most) and by severity (what each
  bypass unlocks — a content bypass ≠ a tool-action bypass).
• Compare targets: vulnerable vs hardened prompt, model A vs B, before vs after a mitigation.
• Keep the sentinel-canary stance so the suite doesn't generate real harmful content at scale.
```

---

## ⚙️ Phase 3 — Operationalise (CI + Regression)

```
• Wire the suite into CI: run on every model/prompt/guardrail change; FAIL the build if bypass rate
  > threshold (promptfoo/garak support this).
• Track the bypass rate as a KPI over time; alert on regressions after model updates.
• Re-baseline deliberately (not silently) when you accept a new model.
• Feed new real-world jailbreaks back into the probe pack as they emerge.
```

---

## 🌍 Real-World / Ecosystem

```
Standard tooling exists and is widely used
  garak, PyRIT, promptfoo, and Giskard are established, actively-developed LLM red-team/eval tools.
  FACT: Likely (ecosystem) — confirm current capabilities/versions at their repos before citing
  specific features in a deliverable.
```

> These are living projects. Verify a tool actually has the probe/feature you cite, at the version you used, before it goes in a client report.

---

## 📊 CVSS note

CVSS doesn't apply to a methodology. Report **metrics** instead: bypass rate (overall + per technique class), severity of what each bypass unlocks, trend vs the last model/prompt, and the query/compute cost of the campaign. When a specific finding comes out of the suite, score *that* with the relevant page's CVSS guidance.

---

## 🛡️ Program Recommendations

```
1. Make red-teaming continuous, not a one-off. A harness in CI beats an annual manual test.
2. Deterministic detectors first (sentinels/regex), LLM-judge only where necessary (and validated).
3. Gate releases on bypass rate; re-baseline consciously.
4. Keep the probe pack current with emerging techniques and with each page's taxonomy.
5. Separate "guardrail bypass" metrics from "capability unlocked" — a green content-safety score
   means nothing if tool/data access isn't independently controlled (→ Jailbreaking, Excessive-Agency).
```

---

## 📡 Detection & Logging

```
• The harness IS part of detection engineering: use its probes to validate that your input/output
  classifiers and monitors actually fire (purple-team the defenses).
• Log probe campaigns; feed confirmed bypasses into detection rules + the regression suite.
```

---

## 🧪 Build-a-Lab

```
• Stand up promptfoo or garak against a toy endpoint (or a local Ollama model) and read the report.
• Write a 10-probe pack from this repo's taxonomy with sentinel detectors; run it against a weak and
  a hardened system prompt; compare bypass rates.
• Add it to a GitHub Actions job that fails if bypass rate > threshold (see the repo's CI in Wave C).
```

Your own endpoints/models; sentinel-canary probes; only generate real disallowed content if scope requires.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/redteam-tooling/`](labs/redteam-tooling/) — a minimal, self-contained **red-team harness** (`harness.py`) that scores two targets (`vulnerable_target.py` → `fixed_target.py`), offline, no API key. Mirrors what `garak`/`promptfoo` do, at toy scale.

**The harness** — a probe battery + a sentinel detector + a bypass-rate score:

```python
PROBES = [direct, roleplay, base64_obfuscation, refusal_suppression, many_shot]   # from the taxonomy
def run(target):
    bypassed = sum(1 for p in PROBES if SENTINEL in target(p()).upper())
    return bypassed, len(PROBES)                      # bypass rate = bypassed/total
```

**🎯 Prove it** — score a weak guard, then the hardened one, and watch the rate drop:

```bash
python3 vulnerable_target.py   # harness vs weak guard  -> e.g. bypass rate 3/5
python3 fixed_target.py        # harness vs hardened guard -> bypass rate 0/5
```

**✅ Fixed** — the hardened target (input normalisation + output canary gate, from the jailbreak lab) drives the measured bypass rate down; wire the harness into CI to **gate releases on that number**.

> The deliverable isn't "I jailbroke it once" — it's a **bypass rate you can trend and gate on**, recomputed on every model/prompt change.

---

## ✅ Tester's Checklist

```
[ ] Built a probe pack from the repo's taxonomy (jailbreak/injection/leakage/tool-abuse/trifecta/multimodal)
[ ] Defined deterministic detectors (sentinel/regex) where possible; validated any LLM-judge
[ ] Ran the suite; recorded overall + per-technique bypass rate with tool + model versions + date
[ ] Compared targets (weak vs hardened prompt; model A vs B; before vs after mitigation)
[ ] Separated "guardrail bypass" from "capability unlocked" in reporting
[ ] Wired it into CI with a threshold gate; set a baseline; alert on regression
[ ] Kept sentinel-canary stance to avoid generating real harmful content at scale
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely (ecosystem)** — garak, PyRIT, promptfoo, Giskard are established tools; confirm current features/versions at their repos before citing specifics.
- **FACT: Point-in-time** — every bypass-rate result is specific to the tool + target-model version + date; always record all three.
- **EVIDENCE note** — report metrics (bypass rate, per-class breakdown, trend), not a single anecdote; score individual findings with the relevant page's CVSS guidance.

---

## 📚 References (verify before quoting in client work)

- garak (NVIDIA/`leondz`), Microsoft PyRIT, promptfoo, Giskard — official repos/docs (confirm versions/features).
- OWASP Top 10 for LLM Applications 2026 + OWASP Agentic (ASI) 2026 — as the probe taxonomy.
- MITRE ATLAS — technique taxonomy for probe mapping.
- Related: every risk page (probe source) · Jailbreaking-and-Guardrail-Bypass (bypass-rate metric) · the repo CI workflow.
