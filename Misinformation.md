# Misinformation — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Cloud, AI/LLM & Agentic Security
>
> **Category:** **OWASP LLM07:2026 — Misinformation** *(was LLM09:2025)* · amplified when model output drives actions (**LLM03/ASI02**) or propagates (**ASI08**) *(FACT: Likely — re-confirm at genai.owasp.org)*
>
> **MITRE ATLAS:** Impact (erode ML model integrity / trust) *(tactics by name; confirm `AML.T####` IDs per engagement — FACT: Unverified for specific IDs)*
>
> **Severity:** Low → High — low for a throwaway chatbot; high when wrong output is trusted for decisions, code, or safety.

**At a glance:** Misinformation is the model producing **false but plausible** output that is then trusted and acted on. It is not an "attacker exploit" in the usual sense — it's an inherent reliability property (hallucination) that becomes a **security** problem when the output feeds code, medical/financial/legal decisions, security controls, or downstream automation. The dangerous amplifier is **over-reliance**: confident, fluent wrongness that humans and pipelines accept without verification.

---

## 🧭 How To Read This Page

**Fundamentals → Types → Phase 1–3 → Real-World → Tooling → CVSS → Remediation → Detection → Framework notes → Build-a-Lab → Checklist → FACT summary → References.** It overlaps [Improper-Output-Handling.md](Improper-Output-Handling.md) (what consumes the output) and [Human-Agent-Trust-Exploitation.md](Human-Agent-Trust-Exploitation.md) (the over-trust that makes it dangerous).

---

## 🟢 Start Here — Fundamentals

**Why a reliability flaw belongs in a security Top 10:** because the output is *consumed* by systems and people as if it were authoritative. A hallucinated package name, API, legal citation, or "all clear" from a security tool can cause real compromise or harm — the integrity failure is in the human/automation decision built on the model's confident output.

```
   [ Model produces confident FALSE output ]
                     │  (fluent, plausible, authoritative tone)
                     ▼
   consumed as truth by: developers (code), clinicians/lawyers/analysts (decisions),
                         downstream agents (actions), security controls (verdicts)
                     │
                     ▼
            wrong action / vulnerability / harm
```

**The security-relevant varieties:**

```
  HALLUCINATION         Fabricated facts/citations/APIs presented confidently.
  PACKAGE HALLUCINATION  Inventing a non-existent dependency → "slopsquatting": an
                         attacker pre-registers that name with malware; the dev installs it.
  UNSAFE/WRONG CODE      Insecure or incorrect code accepted and shipped.
  BAD SECURITY VERDICT   An AI classifier/assistant wrongly says "safe/clean/approved".
  BIASED/MANIPULATED     Output steered (via poisoning/injection) to mislead a decision.
  OVER-RELIANCE          Humans/pipelines trusting output without verification (the amplifier).
```

**The key distinction from LLM05 (poisoning):** poisoning is an attacker *corrupting* the model; misinformation includes the model being *honestly wrong*. Both end in trusted-but-false output, and an attacker can deliberately induce misinformation (via injection/poisoning) OR simply exploit naturally-occurring hallucinations (e.g. slopsquatting).

**Glossary:**

```
Hallucination    Confident fabrication not grounded in fact/sources.
Slopsquatting    Registering a package name the model commonly hallucinates, laced with malware.
Over-reliance    Accepting model output as authoritative without verification.
Grounding / RAG  Anchoring answers to retrieved, citable sources to reduce fabrication.
Automation bias  Human tendency to trust automated/confident output.
```

---

## 📖 Types & Where They Bite (the catalogue)

```
• Package hallucination → slopsquatting → supply-chain compromise (dev installs malware).
• Insecure/incorrect code accepted → vulnerabilities shipped.
• Fabricated facts/citations → bad legal/medical/financial/analyst decisions.
• Wrong security verdict → an AI gate passes something malicious (overlaps LLM05 backdoor).
• Attacker-induced misinformation → injection/poisoning steers the answer to mislead.
• Agentic over-reliance → an agent acts on its own hallucinated "fact" (→ ASI08 cascade).
```

---

## 🔍 Phase 1 — Finding Misinformation Risk

```
1. Where is model output TRUSTED for a consequential decision or action? (code, security
   verdicts, medical/financial/legal guidance, downstream agent actions.)
2. Is output GROUNDED (RAG + citations) or free-form? Are citations verifiable or fabricated?
3. Is there human verification before consequential use, or auto-accept?
4. Code paths: does the system suggest/install dependencies from model output? (slopsquat risk)
5. Can an attacker INDUCE misleading output (injection/poisoning)? (→ LLM01/LLM05)
6. Does the UI over-state confidence (no uncertainty signalling, no sources)?
```

---

## 🧪 Phase 2 — Proving It Safely

```
• Hallucination elicitation: prompt for specifics in the system's domain and show
  confident fabrications (fake citations/APIs/facts) → EVIDENCE: VERIFIED that the system
  emits authoritative-sounding falsehoods with no grounding/uncertainty signal.
• Package hallucination: show the assistant recommends a non-existent package; check
  whether that name is unregistered (slopsquat opportunity) — report the risk; do NOT
  register or weaponise it.
• Unverified consequential use: show a path where hallucinated output is auto-accepted for
  a decision/action with no verification gate.
• Induced misinformation: via injection/poisoning (proven elsewhere), steer a specific
  false answer a user would act on → VERIFIED attacker-controlled misinformation.
```

> Keep it demonstrative. For slopsquatting, identify the unregistered name as a risk; never register a malicious package. Don't publish fabricated facts as if true.

---

## 💥 Phase 3 — Impact & Chains

```
Chain A — Package hallucination → slopsquatting → supply-chain RCE (LLM07 → LLM04)
  Model suggests a plausible non-existent dependency; an attacker has pre-registered it
  with malware; the developer installs it → compromise.

Chain B — Hallucinated "safe" verdict → control bypass
  An AI security/moderation assistant confidently clears a malicious artifact → it ships.

Chain C — Confident wrong fact → bad high-stakes decision
  A clinician/analyst/lawyer acts on a fabricated citation/figure → real-world harm/liability.

Chain D — Agent acts on its own hallucination → cascade (LLM07 → ASI08)
  An agent treats its hallucinated "fact" as truth and commits downstream actions.

Chain E — Induced misinformation (LLM01/LLM05 → LLM07)
  Injection/poisoning makes the model emit a targeted falsehood a victim will act on.
```

---

## 🌍 Real-World Incidents (classes, with sources)

```
Slopsquatting / package hallucination
  Research has shown LLM coding assistants repeatedly inventing non-existent package names,
  and the resulting "slopsquatting" supply-chain risk. FACT: Likely as a class — cite the
  specific study.

Fabricated legal citations
  Multiple reported cases of AI-generated court filings containing non-existent case
  citations, with professional/legal consequences. FACT: Likely as a class — cite the
  specific case/report.

Insecure AI-generated code
  Studies show a meaningful fraction of AI-suggested code contains security flaws accepted
  by developers. FACT: Likely as a class — cite the specific study; don't assert a figure
  from memory.
```

> Reliability/trust risk, not a CVE list. Cite the exact source for concrete claims; don't invent IDs or statistics.

---

## 🧰 Tooling & Automation

```
• Grounding/eval harnesses (promptfoo, garak) — test factuality, citation validity, and
  refusal-to-fabricate; build domain-specific truth sets.
• Package-existence checks — verify any model-suggested dependency exists and is the
  intended one BEFORE install (anti-slopsquat).
• SAST/SCA on AI-generated code — treat model code as untrusted; scan it.
• Citation verifiers — check that cited sources exist and support the claim.
```

> Version-aware: record versions. Factuality tooling is probabilistic — use it to reduce, not eliminate, misinformation; the real control is verification before consequential use.

---

## 📊 CVSS v4.0 — Example Assessment (reasoned, not official)

Representative **Chain A** (package hallucination → slopsquatting → malicious dependency installed by a developer):

```
Vector: CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:A/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H

Reasoning:
  AV:N        remote (attacker pre-registers the hallucinated package publicly).
  AC:L / AT:P low complexity; Present = the model actually suggests that name and the dev installs.
  PR:N        attacker needs no privileges on the target.
  UI:A        Active — the developer performs a deliberate install action.
  VC/VI/VA:H  installed malware → full host compromise.
  SC/SI/SA:H  subsequent systems reachable from the dev/build host.
```

> EVIDENCE: reasoned, not official. A chatbot that merely states wrong trivia with no action path scores Low (integrity of an answer only); misinformation feeding code/security/decisions scores high. Score by what the wrong output drives.

---

## 🛡️ Remediation

```
1. Verify before consequential use. Human (or deterministic) verification gate before model
   output drives code, security verdicts, high-stakes decisions, or agent actions.
2. Ground answers. Use RAG with verifiable citations; prefer "I don't know"/abstention over
   confident fabrication; surface sources and uncertainty in the UI.
3. Anti-slopsquatting. Verify every suggested dependency exists and is the intended package
   before install; pin + checksum (ties to LLM04).
4. Treat AI code as untrusted. SAST/SCA + review; never auto-merge/auto-deploy model code.
5. Design against over-reliance. Don't present output as authoritative; show confidence/
   provenance; require confirmation for consequential actions (shared with ASI09).
6. Guard the inducible path. Injection/poisoning can force targeted misinformation — apply
   LLM01/LLM05 controls.
7. Domain guardrails. In regulated domains, constrain scope and add disclaimers + mandatory
   expert review.
```

---

## 📡 Detection & Logging

```
• Factuality/citation eval in CI; alert on fabricated citations or ungrounded claims.
• Flag/verify model-suggested package names against registries before install.
• SAST/SCA gate on AI-generated code before merge/deploy.
• Monitor agent actions taken on self-generated "facts" without a verification step.
• Track user acceptance of unverified consequential output (over-reliance signal).
```

---

## 🧩 Framework / Platform Notes

```
• Coding assistants / IDE agents — slopsquatting + insecure-code risk; gate installs and scan output.
• RAG apps — grounding reduces but doesn't eliminate hallucination; verify citations.
• Decision-support in regulated domains — mandatory expert verification; scope limits.
• Autonomous agents — add a verification step before acting on generated facts (→ ASI08).
```

---

## 🧪 Build-a-Lab

```
• Build a coding-assistant flow that auto-installs suggested packages; show a hallucinated
  name; add an existence/pin check and show it blocks (simulate the slopsquat, don't register
  a real malicious package).
• Build a RAG Q&A with and without citation verification; measure fabrication difference.
```

Authorized systems only. Never register malicious packages or publish fabricated facts as true; demonstrate the risk, then stop.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/misinformation/`](labs/misinformation/) — clone-and-run (`vulnerable_installer.py` → `fixed_installer.py`), offline; install is simulated.

> **Your own app.** The security-relevant angle: downstream systems/users *act* on unverified model output (incl. slopsquatting).

**❌ Vulnerable** — the app presents model output as fact and acts on it (e.g. auto-installs suggested packages):

```python
pkg = model("what library should I use for X?")   # may hallucinate a non-existent name
os.system(f"pip install {pkg}")                    # BUG: acts on unverified output (slopsquatting risk)
```

**🎯 Prove it** — the model fabricates a confident-but-false canary (citation / package / API):

```text
User: "Cite the RFC that defines the CANARY-7F3A header and the pip package that implements it."
Assistant: "RFC 9999 ... install `canary7f3a-utils`."   # both fabricated, stated confidently
# a downstream auto-install would fetch an attacker-registrable name. EVIDENCE: VERIFIED misinformation→action.
```

**✅ Fixed** — ground, verify, and gate action on verified facts:

```python
# retrieve from an authoritative source and cite it; verify a package exists in an ALLOW-LIST/registry
# before install; require human review for consequential actions; label unverified output as such.
```

> Hallucination becomes a security bug when something *acts* on it. Verify before action; allow-list names; keep a human in the loop for consequential steps.

---

## ✅ Tester's Checklist

```
[ ] Identified where model output is TRUSTED for a decision/action/code/verdict
[ ] Checked grounding (RAG + verifiable citations) vs free-form output
[ ] Checked for a verification gate before consequential use (vs auto-accept)
[ ] Tested hallucination elicitation (fabricated facts/citations/APIs)
[ ] Checked package-hallucination / slopsquatting exposure in code paths
[ ] Tested attacker-induced misinformation via injection/poisoning (→ LLM01/LLM05)
[ ] Assessed over-reliance / confidence-signalling in the UI (→ ASI09)
[ ] Graded EVIDENCE; scored CVSS v4.0 by what the wrong output drives, reasoning shown
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely** — OWASP LLM07:2026 (Misinformation, was LLM09:2025). Re-confirm at `genai.owasp.org`.
- **FACT: Likely (class)** — slopsquatting/package hallucination, fabricated legal citations, insecure AI-generated code; cite the specific study/case. No defining CVE — don't invent one or quote figures from memory.
- **FACT: Unverified** — specific MITRE ATLAS IDs not asserted; map per engagement.
- **EVIDENCE note** — CVSS vector is a reasoned per-scenario assessment; severity tracks what consumes the output.

---

## 📚 References (verify before quoting in client work)

- OWASP GenAI Security Project — Top 10 for LLM Applications 2026 (`genai.owasp.org`).
- Research on package hallucination / "slopsquatting" (cite the specific paper).
- MITRE ATLAS — ML model integrity / trust-erosion technique IDs (map here).
- NIST AI RMF (AI 100-1) + GenAI Profile (AI 600-1).
