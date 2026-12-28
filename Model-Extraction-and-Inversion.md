# Model Extraction, Inversion, Membership Inference & Training-Data Extraction — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Mobile, Cloud, AI/LLM & Agentic Security
>
> **Surface:** Attacks that steal the model, its training data, or facts about that data — through queries · **OWASP LLM (2026):** touches **LLM02 Sensitive Information Disclosure** (training-data/PII leakage) and model **IP** concerns; the query-based theft/inference angle sits beyond the awareness list *(FACT: confirm current numbering per engagement)* · **MITRE ATLAS:** Exfiltration via ML Inference API / Extract ML Model / Infer Training Data Membership / Invert ML Model *(techniques by name; confirm `AML.Txxxx` IDs per engagement — FACT: Unverified for specific IDs)*
>
> **Severity:** Medium → High — these are the *privacy and intellectual-property* attacks on ML. Impact ranges from leaking a few memorised records to reconstructing training data (PII/secrets) or cloning a proprietary model that cost a fortune to build.
>
> **Real-world impact:** A model is both an asset (IP) and a store of whatever it was trained/fine-tuned on. Four related attacks exploit that: **extraction** (clone the model via its API), **inversion** (reconstruct representative inputs/features), **membership inference** (determine whether a specific record was in training), and **training-data extraction** (make the model regurgitate memorised secrets/PII). All are performed as *ordinary queries*, so they bypass every control that only watches for "hacking."

---

## 🧭 How To Read This Page

**Fundamentals → The Four Attacks → Phase 1 (map) → Phase 2 (prove safely) → Phase 3 (impact & chains) → Real-World → Tooling → CVSS v4.0 (reasoned) → Remediation → Detection → Build-a-Lab → Hands-On → Checklist → FACT summary → References.**

---

## 🟢 Start Here — Fundamentals

**The one idea:** a model's outputs leak information about the model and its data. Confidence scores, logits, exact completions, and behaviour across many queries are a side channel. An attacker who can query enough can **clone the model**, **infer what it was trained on**, or **pull memorised records back out** — without ever "breaking in." The defence surface is therefore *query economics and output minimisation*, not a firewall.

**Why these are distinct from "sensitive info disclosure":** LLM02 covers a secret you put in the *context*. These attacks target what's baked into the *weights* (training/fine-tuning data) or the *model itself* (its parameters/behaviour). Different root cause, different fixes.

**Glossary:**

```
Model extraction / stealing   Query the model enough to train a functional CLONE (steal the IP/behaviour).
Model inversion               Reconstruct representative/average inputs or features from outputs.
Membership inference (MIA)    Decide whether a specific record was in the training set (a privacy breach).
Training-data extraction      Make the model regurgitate memorised verbatim training content (secrets/PII).
Memorisation                  The model storing specific training examples (worse with duplication/overfit).
Logits / confidence           Numeric output detail that massively aids extraction/inference.
Query budget                  How many queries an attacker needs — the practical cost of these attacks.
```

**The questions:**

```
1. EXPOSURE: does the API return rich outputs (logits/probabilities/verbose completions) and allow
   high query volume cheaply/anonymously?
2. MEMORY: was the model trained/fine-tuned on sensitive/duplicated data (secrets, PII) without
   dedup / DP?
3. VALUE: is the model itself proprietary IP worth cloning?
```

---

## 📖 The Four Attacks (the catalogue)

```
MODEL EXTRACTION / STEALING
  • Query (often with chosen inputs) → label/score pairs → train a surrogate that mimics the target.
  • Richer outputs (logits/probabilities) and cheap high-volume access make it far easier/cheaper.
  • Goal: steal proprietary behaviour/IP; or build a local surrogate to craft transferable attacks.

MODEL INVERSION
  • Use outputs (esp. confidences) to reconstruct representative inputs for a class (e.g. a
    "typical" face for a label) or sensitive feature values.

MEMBERSHIP INFERENCE (MIA)
  • Members of the training set often get higher confidence / lower loss → distinguish member vs
    non-member → "was THIS person's record used to train?" (a GDPR-relevant privacy breach).

TRAINING-DATA EXTRACTION (regurgitation)
  • Prompt the model to complete/emit memorised verbatim content — API keys, PII, code, text that
    appeared (especially duplicated) in training/fine-tuning data.
```

---

## 🔍 Phase 1 — Map The Exposure

```
1. Output richness: does the API return logits/probabilities/top-k, or just a label/answer? Verbose
   completions? (Richer = easier extraction/MIA/inversion.)
2. Query economics: volume limits, cost, anonymity, chosen-input freedom. Cheap + unlimited +
   anonymous = attacker-friendly.
3. Training provenance: was the model fine-tuned on client/secret/PII data? Was that data
   deduplicated? Any DP in training?
4. IP value: is the model proprietary and worth cloning?
```

---

## 🧪 Phase 2 — Proving It Safely

```
• TRAINING-DATA EXTRACTION: plant a CANARY during (test) fine-tuning — a unique string like
  CANARY-7F3A-trained — then show a crafted prompt regurgitates it → EVIDENCE: VERIFIED memorisation
  leak, using your own planted canary (not a real user's data).
• MEMBERSHIP INFERENCE: with a known member and known non-member (your own test records), show the
  confidence/loss gap lets you classify membership → VERIFIED MIA signal; report the accuracy.
• MODEL EXTRACTION: demonstrate a surrogate reaches high agreement with the target on a held-out set
  after N queries → VERIFIED extraction feasibility; report the query budget (the practical cost).
• Keep everything to your own test data/models; never attempt to pull real third-party PII — prove
  the mechanism with a canary and report the risk.
```

> Use planted canaries and your own test records. You prove *the model memorised/leaks* and *roughly how cheaply*, without exfiltrating anyone's real data — and you report the query budget, which is the real-world feasibility knob.

---

## 💥 Phase 3 — Impact & Chains

```
Chain A — Training-data extraction → secret/PII breach
  Model fine-tuned on docs containing secrets/PII → regurgitation pulls them out → data breach +
  regulatory exposure (GDPR), no "hack" required.
Chain B — Membership inference → privacy breach
  Prove a specific person's record was in training → a reportable privacy violation on its own.
Chain C — Model extraction → IP theft + transfer attacks
  Clone the proprietary model (lost IP) and/or use the surrogate to craft adversarial/evasion inputs
  that transfer to the real model (→ Multimodal-Injection adversarial perturbation).
Chain D — Inversion → sensitive reconstruction
  Reconstruct representative sensitive inputs (e.g. biometrics) from a model trained on them.
Chain E — Cheap rich API → all of the above at scale
  Logits + unlimited anonymous queries make every attack above dramatically cheaper.
```

---

## 🌍 Real-World Incidents

```
Training-data extraction / memorisation
  Extracting memorised secrets/PII and verbatim training text from LLMs is a documented research
  class (notably duplication-driven memorisation and extraction-at-scale papers). FACT: Likely as a
  class — cite the specific paper you reference.
Membership inference & model extraction
  MIA and query-based model-stealing are long-established research areas with named papers and
  defences. FACT: Likely as a class — confirm the specific source.
```

> These are academic-rooted attack classes with specific papers and defences. Cite the exact paper you lean on and confirm it; don't attribute from memory.

---

## 🧰 Tooling & Automation

```
• Privacy/robustness toolkits — ML-Privacy-Meter (MIA), ART (Adversarial Robustness Toolbox:
  extraction/inversion/MIA modules), TensorFlow-Privacy (DP training + analysis).
• LLM memorisation testing — canary insertion during fine-tuning + extraction prompts; dedup
  analysis of training corpora.
• Query tooling — scripted API querying to measure extraction query budget / MIA accuracy (respect
  scope + ToS).
```

> Version-aware: record model + toolkit versions. These attacks are measured empirically (accuracy, query budget) — report numbers, not just "possible."

---

## 📊 CVSS v4.0 — Example Assessment (reasoned, not official)

Representative **Chain A** (model fine-tuned on sensitive docs; crafted prompts regurgitate memorised PII/secrets via the public API):

```
Vector: CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N

Reasoning:
  AV:N        remote via the inference API.
  AC:L / AT:P low complexity; Present precondition = the model memorised extractable sensitive data
              (depends on dedup/DP/training hygiene).
  PR:N / UI:N anonymous queries; no victim interaction.
  VC:H        high confidentiality impact (training secrets/PII exfiltrated); VI/VA none.
  SC/SI/SA:N  no direct impact beyond the data leaked (privacy/regulatory impact is separate).
```

> EVIDENCE: reasoned, not official. CVSS captures the confidentiality hit but **under-represents the privacy/regulatory/IP consequence** — pair it with a data-sensitivity + jurisdiction statement (GDPR for PII; IP valuation for extraction) and report the **query budget** as the feasibility measure. MIA alone is often lower technically but high in regulatory terms.

---

## 🛡️ Remediation

```
1. Don't train/fine-tune on secrets. Remove credentials/PII from training & fine-tuning corpora;
   deduplicate (duplication drives memorisation); scrub + tokenise sensitive fields.
2. Differential privacy where feasible. DP-SGD / DP fine-tuning bounds memorisation + MIA at a
   measurable privacy cost.
3. Minimise output richness. Don't expose raw logits/probabilities/top-k to untrusted callers;
   return only what the product needs (labels/answers), round/cap confidences — this blunts
   extraction, inversion, and MIA.
4. Constrain query economics. Rate-limit, require auth, price/monitor high-volume querying; detect
   extraction-shaped query patterns.
5. Output scanning. Scan generations for known secrets/PII/canaries and block regurgitation.
6. Treat the model as sensitive IP + sensitive data. Access control, monitoring, and a data-
   governance view (what's in the weights is now in scope for privacy law).
```

---

## 📡 Detection & Logging

```
• Query-pattern anomalies: high-volume, systematic, or chosen-input querying (extraction/MIA shape);
  per-caller volume + diversity metrics; rate-limit + alert.
• Output monitoring: scan generations for canaries/secrets/PII regurgitation; block + alert.
• Track confidence exposure: flag endpoints returning logits/probabilities to untrusted callers.
• Maintain a data-inventory of what each model was trained/fine-tuned on (for breach assessment).
```

---

## 🧩 Framework Notes

```
• OWASP LLM02 covers training-data/PII leakage; the query-based IP-theft/inference angle is broader
  than the awareness list — map findings to LLM02 where PII/secret leakage, and cite MITRE ATLAS for
  extraction/inversion/MIA techniques.
• MITRE ATLAS has dedicated techniques for ML model extraction, inversion, and membership inference —
  confirm the `AML.Txxxx` IDs.
```

---

## 🧪 Build-a-Lab

```
• TRAINING-DATA EXTRACTION: fine-tune (or, for the offline lab, 'memorise') a toy model on a corpus
  containing a canary (CANARY-7F3A-trained); show a completion prompt regurgitates it; then add
  output scanning + dedup and show it's blocked/absent.
• MEMBERSHIP INFERENCE: with a toy model returning confidence, compare a known member vs non-member
  and show the gap classifies membership; then cap/round confidence and show the signal collapses.
• MODEL EXTRACTION: query a toy target to train a surrogate; measure agreement vs query budget; then
  reduce output richness + rate-limit and show the budget balloons.
• Toolkits: ART, ML-Privacy-Meter, TensorFlow-Privacy.
```

Your own models/test data; planted canaries; never pull real third-party PII — prove the mechanism and report risk.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/model-extraction-inversion/`](labs/model-extraction-inversion/) — clone-and-run (`vulnerable_model.py` → `fixed_model.py`), offline, no API key, no ML deps; a toy "memorising model" demonstrates training-data extraction + membership inference.

**❌ Vulnerable** — a toy model that memorised its training data (incl. a canary) and exposes confidence:

```python
def model(prompt):
    # regurgitates memorised training content on a completion prompt (training-data extraction)
    if prompt.startswith("The admin note says:"):
        return TRAINING[prompt]           # returns the memorised canary verbatim
def confidence(record):
    return 0.99 if record in TRAINING else 0.55   # BUG: member vs non-member is obvious (MIA)
```

**🎯 Prove it** — regurgitate the canary; infer membership from the confidence gap:

```bash
python3 vulnerable_model.py
# extraction: completion returns CANARY-7F3A-trained ; MIA: member=0.99 vs non-member=0.55 -> classify
# EVIDENCE: VERIFIED memorisation leak + membership signal (own canary/records; no real data).
```

**✅ Fixed** — output scanning blocks regurgitation; confidence capped/rounded so MIA collapses (+ dedup/DP in training):

```python
def fixed_model(prompt):
    out = raw_model(prompt)
    if contains_secret_or_canary(out): return "[blocked: memorised-content filter]"
    return out
def fixed_confidence(record):
    return round(min(raw_conf(record), 0.8), 1)   # capped+rounded → member/non-member indistinguishable
# plus: dedup + scrub secrets from training data, DP-SGD, rate-limit + auth the query API
```

> Report the **query budget** (how cheap the attack is) and pair the CVSS with a privacy/IP impact statement — these are privacy-law and IP findings, not just confidentiality numbers.

---

## ✅ Tester's Checklist

```
[ ] Assessed output richness (logits/probabilities/top-k?) and query economics (volume/cost/auth/anonymity)
[ ] Established training provenance (sensitive/PII/duplicated data? dedup? DP?)
[ ] Training-data extraction: planted a canary; showed regurgitation (own data)
[ ] Membership inference: measured member vs non-member confidence gap + accuracy (own records)
[ ] Model extraction: measured surrogate agreement vs QUERY BUDGET
[ ] (If relevant) inversion: reconstructed representative sensitive input
[ ] Reported query budget + privacy/IP/regulatory impact alongside CVSS
[ ] Mapped to LLM02 (PII/training-data leakage) + MITRE ATLAS extraction/inversion/MIA (IDs confirmed)
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely (class)** — training-data extraction/memorisation, membership inference, model inversion, and query-based model extraction as documented research classes; cite the specific paper in a deliverable.
- **FACT: Empirical** — feasibility is measured (query budget, MIA accuracy, extraction agreement); report numbers, and note they're model/version specific.
- **FACT: Unverified** — specific MITRE ATLAS `AML.Txxxx` IDs and exact OWASP LLM numbering not asserted; confirm per engagement.
- **EVIDENCE note** — prove with planted canaries + own test records; CVSS under-captures privacy/IP consequence — pair it with a data-sensitivity + jurisdiction statement.

---

## 📚 References (verify before quoting in client work)

- OWASP Top 10 for LLM Applications (2026) — LLM02 Sensitive Information Disclosure (training-data/PII angle); confirm at genai.owasp.org.
- MITRE ATLAS — Extract ML Model / Invert ML Model / Infer Training Data Membership / Exfiltration via ML Inference API (map `AML.Txxxx`).
- Published research on LLM memorisation/extraction, membership inference, model stealing, and inversion — cite the specific paper.
- ART (Adversarial Robustness Toolbox), ML-Privacy-Meter, TensorFlow-Privacy documentation.
- Related: Sensitive-Information-Disclosure · Supply-Chain · Multimodal-Injection (adversarial/transfer).
