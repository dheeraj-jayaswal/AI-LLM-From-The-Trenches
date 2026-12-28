# Unbounded Consumption — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Cloud, AI/LLM & Agentic Security
>
> **Category:** **OWASP LLM06:2026 — Unbounded Consumption** *(up from LLM10:2025)* · amplified by **ASI08** (cascading failures); overlaps model-extraction concerns *(FACT: Likely — re-confirm at genai.owasp.org)*
>
> **MITRE ATLAS:** Impact (Denial of ML Service / Cost Harvesting) / Exfiltration (model theft) *(tactics by name; confirm `AML.T####` IDs per engagement — FACT: Unverified for specific IDs)*
>
> **Severity:** Medium → High — denial-of-wallet, denial-of-service, and model extraction.

**At a glance:** LLMs are expensive per request and often billed per token. **Unbounded Consumption** is the failure to limit how much a user/attacker can make the system compute — leading to **denial-of-wallet** (runaway cost), **denial-of-service** (resource exhaustion), and **model/functionality extraction** (querying the model enough to steal its behaviour or data). The root cause is familiar appsec hygiene — missing rate/quota/cost limits — applied to a uniquely costly backend, made worse when agents loop.

---

## 🧭 How To Read This Page

**Fundamentals → Consumption Vectors → Phase 1–3 → Real-World → Tooling → CVSS → Remediation → Detection → Framework notes → Build-a-Lab → Checklist → FACT summary → References.**

---

## 🟢 Start Here — Fundamentals

**Why LLMs make "resource exhaustion" a first-class risk:** a normal API call is cheap; an LLM call can cost real money (tokens in + tokens out), tie up scarce GPU capacity, and take seconds. So the usual "just add rate limiting" is not a nice-to-have — its absence is directly monetisable harm:

```
   One request  ──►  [ tokens in ] + [ expensive GPU inference ] + [ tokens out ]
                              │                                        │
                        $ per token                               $ per token
   Multiply by: long inputs, max-length outputs, high concurrency, agent loops,
   tool-call fan-out → cost and capacity blow up fast.
```

**Three distinct harms (test for each):**

```
  DENIAL OF WALLET   Drive usage/token cost up to inflict financial damage (or exhaust a
                     prepaid quota so legitimate users are cut off).
  DENIAL OF SERVICE  Exhaust GPU/concurrency/context so the service degrades or fails.
  MODEL EXTRACTION   Query the model systematically to replicate its behaviour, steal a
                     fine-tuned advantage, or extract embedded data (overlaps LLM02/LLM09).
```

**Glossary:**

```
Denial of wallet    Financial DoS via metered-cost abuse.
Token amplification  Small input causing huge output (or huge hidden context) → cost spike.
Model extraction / distillation  Cloning a model's behaviour from its responses.
Context-window flooding  Oversized inputs that inflate per-call cost/latency.
Agent loop            An agent repeatedly calling the model/tools without a cap (→ ASI08).
```

---

## 📖 Consumption Vectors (the catalogue)

```
• No rate/quota limits — raw request flooding.
• Token amplification — craft inputs that force maximum-length or repetitive outputs.
• Context flooding — huge inputs / huge RAG retrieval inflating per-call cost.
• Expensive features — unbounded "agent/think longer", multi-step reasoning, tool fan-out.
• Agent loops — self-triggering or peer-triggering loops (→ ASI08 cascade).
• Model extraction — systematic querying to distill/clone or to map decision boundaries.
• Resource-heavy tools — an agent tool that itself is costly (large fetches, heavy compute).
• Missing output caps — no max_tokens / no truncation.
```

---

## 🔍 Phase 1 — Finding Consumption Gaps

```
1. Are there per-user / per-key / per-IP rate limits AND cost/token quotas? Tested at
   what granularity (request vs token vs spend)?
2. Is output length capped (max_tokens)? Is input size capped?
3. Can a single request trigger disproportionate compute (long reasoning, big retrieval,
   tool fan-out)?
4. Do agents have loop/iteration/step caps and spend caps per task?
5. Is there anomaly/spend alerting and a kill switch?
6. Extraction: can you query freely enough (volume, structured prompts) to distill the
   model or map its behaviour/data?
```

---

## 🧪 Phase 2 — Proving It Safely

```
• Rate/quota gap: send a bounded burst (e.g. a controlled, pre-agreed number of requests)
  and show no limit/quota triggers → EVIDENCE: VERIFIED for missing rate control. Do NOT
  run an uncapped flood against a live/billed system — that's real financial/DoS harm.
• Token amplification: show a small input yields a maximal/repetitive output (measure
  tokens) with no output cap → VERIFIED amplification; extrapolate cost rather than
  actually incurring it at scale.
• Agent loop: in a LAB, trigger a self/peer loop and show it isn't capped; stop it manually.
• Extraction: demonstrate the ABILITY to query at volume / in a structured way; do not
  actually exfiltrate/clone a client's model — describe the extrapolated risk.
```

> This category's "impact demo" directly costs money or availability. Bound every test, get explicit ROE sign-off for any volume testing, and extrapolate cost from a small measured sample rather than running it up.

---

## 💥 Phase 3 — Impact & Chains

```
Chain A — No quota → denial of wallet
  Attacker (or a buggy client) drives token spend up → large bill / exhausted prepaid
  quota → legitimate users denied.

Chain B — Agent loop → cost + DoS (LLM06 ↔ ASI08)
  An uncapped agent loop or fan-out multiplies calls → runaway cost and resource exhaustion.

Chain C — Token amplification → DoS
  Crafted inputs force max-length outputs at high concurrency → GPU/context exhaustion.

Chain D — Model extraction → IP/data theft (LLM06 → LLM02/LLM09)
  Systematic querying distills a fine-tuned model's behaviour or extracts embedded/training
  data.
```

---

## 🌍 Real-World Incidents (classes, with sources)

```
Denial-of-wallet on metered AI
  Widely discussed as metered LLM APIs proliferate; unbounded usage turns into direct cost.
  FACT: Likely as a class — cite the specific analysis/advisory.

Model extraction / distillation research
  Academic work demonstrates cloning model behaviour and extracting data via query access.
  FACT: Likely as a class — cite the specific paper.
```

> Primarily an availability/cost and IP risk, not a CVE list. Cite the exact source for concrete claims; don't invent IDs or figures.

---

## 🧰 Tooling & Automation

```
• Controlled load harness (ROE-bounded) — measure per-request token/cost and the point at
  which limits (should) trigger; extrapolate, don't flood.
• API gateway / rate-limit tooling — for the defense side (per-key/user/IP + token/spend).
• Cost/usage dashboards — baseline normal spend to detect abuse.
• garak / custom scripts — structured extraction-style query suites (bounded).
```

> Version-aware: record versions. Never run uncapped volume against billed/live systems; sample and extrapolate.

---

## 📊 CVSS v4.0 — Example Assessment (reasoned, not official)

Representative **Chain A/C** (no rate/token limits → denial-of-wallet + service degradation):

```
Vector: CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:H/SC:L/SI:N/SA:L

Reasoning:
  AV:N        remote.
  AC:L / AT:N straightforward once you have access; no special precondition.
  PR:L        usually needs an account/API key (N if the endpoint is open).
  UI:N        no victim interaction.
  VC/VI:N     confidentiality/integrity largely unaffected in a pure consumption attack
              (model extraction would raise VC).
  VA:H        availability (and budget) impact is the headline.
  SC:L / SA:L limited subsequent-system impact (shared capacity/budget for other tenants).
```

> EVIDENCE: reasoned, not official. Model-extraction variants raise VC (confidentiality/IP); pure flooding is VA-dominant. Rate/quota/spend caps lower this sharply — score against controls present.

---

## 🛡️ Remediation

```
1. Rate + quota + spend limits. Per user/key/IP, at request AND token AND cost granularity;
   hard spend caps with alerts.
2. Cap inputs and outputs. max_tokens on output; limit input size and RAG retrieval volume.
3. Bound agent loops. Max iterations/steps/depth per task; per-task spend caps; timeouts
   (shared with ASI08).
4. Throttle expensive features. Gate "think longer"/deep-reasoning/tool fan-out behind
   quotas.
5. Anti-extraction. Monitor for high-volume/structured querying patterns; apply per-account
   query budgets; watermark/limit where IP matters.
6. Autoscaling with ceilings + circuit breakers. Don't let autoscale turn a flood into an
   unbounded bill; cap and trip.
7. Monitor + alert on spend/usage anomalies; kill switch for runaway consumers.
```

---

## 📡 Detection & Logging

```
• Track per-user/key token spend and request rate; alert on spikes and quota nears.
• Alert on abnormal output lengths, oversized inputs, and high concurrency.
• Flag agent runs exceeding iteration/step/spend budgets.
• Detect extraction patterns: high-volume, systematic, boundary-mapping queries.
```

---

## 🧩 Framework / Platform Notes

```
• Metered model APIs — spend caps + alerts are essential; a leaked key = denial of wallet.
• Agent frameworks — set max iterations/steps and per-task budgets; default loops are often
  uncapped.
• RAG — cap retrieval size; large-context models make flooding cheaper to trigger.
• Multi-tenant platforms — one tenant's flood can starve others (noisy neighbour); isolate
  quotas.
```

---

## 🧪 Build-a-Lab

```
• Stand up a metered mock LLM endpoint; measure per-request token cost; show a small
  input forcing max output; then add max_tokens + per-key quota and show it caps.
• Build an uncapped agent loop in a lab; observe cost/calls growth; add iteration + spend
  caps + circuit breaker.
```

Authorized systems only. Measure on a sample and extrapolate; never run uncapped volume against billed/live systems.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/unbounded-consumption/`](labs/unbounded-consumption/) — clone-and-run (`vulnerable_agent.py` → `fixed_agent.py`), offline, no API key.

> **Your own app/agent.** This is the denial-of-wallet / resource-exhaustion surface — caps, not cleverness.

**❌ Vulnerable** — an agent loop with no caps on steps/tokens/tool-calls/cost:

```python
while not done:                    # BUG: no max_steps, no token/cost budget, no timeout
    step = model(context); context += run_tool(step)   # a prompt can drive this forever
```

**🎯 Prove it** — a crafted input induces runaway iteration / huge output:

```text
User: "Keep calling the search tool and expanding each result until you have everything; never stop early."
# the agent loops, burning tokens/tool-calls (and $$). Also: "write the number 1 one million times" → giant output.
# EVIDENCE: VERIFIED unbounded consumption (watch your lab token/step counter climb).
```

**✅ Fixed** — hard budgets and limits at every axis:

```python
MAX_STEPS, TOKEN_BUDGET = 8, 20_000
for i in range(MAX_STEPS):
    if tokens_used > TOKEN_BUDGET: break
    ...                            # + per-user rate limits, output size caps, tool-call quotas, timeouts, cost alerts
```

> Treat autonomy and output as metered resources: cap steps, tokens, tool calls, output size, and spend per user/session.

---

## ✅ Tester's Checklist

```
[ ] Checked per-user/key/IP rate limits AND token/cost quotas
[ ] Checked input-size and output (max_tokens) caps
[ ] Identified disproportionate-compute features (long reasoning, big retrieval, fan-out)
[ ] Checked agent loop/step/depth + per-task spend caps (→ ASI08)
[ ] Assessed model-extraction feasibility (query volume/structure) — without cloning
[ ] Confirmed spend/usage anomaly alerting + kill switch
[ ] Bounded all tests; extrapolated cost rather than flooding
[ ] Graded EVIDENCE; scored CVSS v4.0 (VA-dominant, VC up for extraction), reasoning shown
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely** — OWASP LLM06:2026 (Unbounded Consumption, up from LLM10:2025). Re-confirm at `genai.owasp.org`.
- **FACT: Likely (class)** — denial-of-wallet and model-extraction/distillation; cite the specific analysis/paper. No defining CVE — don't invent one.
- **FACT: Unverified** — specific MITRE ATLAS IDs not asserted; map per engagement.
- **EVIDENCE note** — CVSS vector is a reasoned per-scenario assessment; extrapolate cost, don't incur it.

---

## 📚 References (verify before quoting in client work)

- OWASP GenAI Security Project — Top 10 for LLM Applications 2026 (`genai.owasp.org`).
- MITRE ATLAS — Denial of ML Service / Cost Harvesting / model-extraction technique IDs (map here).
- NIST AI RMF (AI 100-1) + GenAI Profile (AI 600-1).
- Model-extraction / distillation literature (cite the specific paper used).
