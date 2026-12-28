# AI Governance & Compliance Mapping — AI Security Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Mobile, Cloud, AI/LLM & Agentic Security
>
> **Surface:** Tying offensive AI findings to governance obligations (the consultant/domain angle) · **Frameworks:** NIST AI RMF 1.0 · EU AI Act (Regulation (EU) 2024/1689) · ISO/IEC 42001:2023 · (with OWASP LLM/ASI 2026 + MITRE ATLAS as the technical taxonomy)
>
> **Severity:** N/A technically — but a finding that maps to a *mandatory* obligation (not just best practice) changes its business weight entirely. This page translates "we jailbroke the agent" into "this is a gap against obligation X."
>
> **Real-world impact:** Clients increasingly don't just want to know *that* an AI system is insecure — they want to know *which obligation it breaches* and *who owns the risk*. An offensive finding mapped to NIST AI RMF functions, EU AI Act requirements, and ISO/IEC 42001 controls becomes something a board and a regulator understand. This page is the bridge between the attack pages and governance, with the key regulatory facts pinned to primary sources and dated — because these regimes are mid-rollout and change.

> ⚠️ **Not legal advice.** Jurisdiction, role (provider vs deployer), and system risk-class change every obligation here. Confirm the current text and your client's classification with qualified counsel/the regulator before anything goes in a deliverable. Dates below are mid-rollout and have already shifted once.

---

## 🧭 How To Read This Page

**Fundamentals → The Three Regimes (verified) → Phase 1 (classify) → Phase 2 (map findings) → Phase 3 (report to owners) → Mapping Table → Tooling → Remediation/Program → Build-a-Lab → Hands-On → Checklist → FACT summary → References.**

---

## 🟢 Start Here — Fundamentals

**The one idea:** governance frameworks don't test your system — *you* do (the other pages). Their value to a tester is **translation and leverage**: mapping a technical finding to a named obligation tells the client how much it matters and who must act. A jailbreak that lets a public assistant produce prohibited output isn't just a bug; depending on the system it may touch EU AI Act transparency duties, a NIST MEASURE gap, and an ISO/IEC 42001 control gap.

**Three complementary regimes:**

```
NIST AI RMF    Voluntary US framework — a RISK-MANAGEMENT structure (what good looks like).
EU AI Act      Binding EU LAW — obligations scaled by risk class (what you MUST do, with fines).
ISO/IEC 42001  Certifiable MANAGEMENT-SYSTEM standard (how to run AI governance, auditable).
```

They layer: ISO 42001 gives the management system, NIST AI RMF the risk practices, the EU AI Act the legal floor (where in scope).

---

## 📖 The Three Regimes (verified this session — confirm per engagement)

```
NIST AI RMF 1.0  — FACT: Verified
  • Doc: NIST AI 100-1, "AI Risk Management Framework (AI RMF 1.0)", released January 26, 2023.
  • Voluntary. Core = four functions: GOVERN, MAP, MEASURE, MANAGE (GOVERN is cross-cutting).
  • Companion: Generative AI Profile = NIST AI 600-1 (released July 26, 2024).
  • Status: AI RMF 1.0 is being revised (noted under the US AI Action Plan) — confirm current version.

EU AI Act — Regulation (EU) 2024/1689  — FACT: Verified (dates are mid-rollout; re-confirm)
  • First comprehensive AI law; ENTERED INTO FORCE 1 August 2024; application is phased.
  • 2 Feb 2025: prohibited practices + AI-literacy duties apply.
  • 2 Aug 2025: GPAI (general-purpose AI) model obligations + governance + penalties apply.
  • 2 Aug 2026: general application + Article 50 transparency duties.
  • High-risk timelines were DEFERRED by the "AI Digital Omnibus": Annex III high-risk → 2 Dec 2027
    (was 2 Aug 2026); Annex I product-embedded high-risk → 2 Aug 2028 (was 2 Aug 2027).
    FACT: Likely/evolving — the Omnibus amendment is recent; confirm the final adopted dates at EUR-Lex.
  • Max fines: up to €35,000,000 or 7% of global annual turnover (prohibited-practice tier).
  • Obligations scale by role (provider/deployer/importer/distributor) and risk class
    (prohibited / high-risk / limited-risk transparency / minimal).

ISO/IEC 42001:2023  — FACT: Verified
  • "Information technology — Artificial intelligence — Management system"; first edition, 2023-12-18.
  • World's first certifiable AI management system (AIMS) standard; Annex A reference controls
    (reported as 38 controls). European adoption published as BS EN ISO/IEC 42001:2026
    (no technical differences). Confirm control count/text against the standard.
```

> These dates/identifiers were confirmed against primary sources (NIST, EUR-Lex/EU bodies, ISO) during this session's research. They are **mid-rollout** — especially the EU AI Act high-risk dates, which already moved once — so re-verify before any client deliverable.

---

## 🔍 Phase 1 — Classify The System

```
1. ROLE: is the client a provider, deployer, importer, or distributor? (EU AI Act obligations differ.)
2. RISK CLASS (EU AI Act): prohibited? high-risk (Annex I/III)? limited-risk (transparency)? minimal?
3. JURISDICTION: EU market nexus? US federal/sector? other? (decides which regime binds vs informs.)
4. SCOPE of the AI system + data classes (PII? safety-critical? → raises the regime obligations).
```

---

## 🔗 Phase 2 — Map Findings To Obligations

```
For each technical finding (from the attack pages), record:
  • NIST AI RMF function(s) it implicates (usually MEASURE/MANAGE for a security gap, GOVERN for
    process gaps).
  • EU AI Act area it touches (if in scope): transparency (Art. 50), risk-management/robustness for
    high-risk, GPAI obligations, or a prohibited-practice line.
  • ISO/IEC 42001 control area (Annex A) the gap maps to (governance/operational control).
  • Whether the obligation is MANDATORY (law), expected (cert), or best-practice (voluntary).
```

---

## 📣 Phase 3 — Report To The Right Owner

```
• Translate each finding into: the obligation it breaches, the owner (provider vs deployer), the
  mandatory-vs-advisory status, and the business/regulatory consequence (incl. fine exposure where
  the EU AI Act binds).
• Keep the technical EVIDENCE grade separate from the FACT grade on the regulatory citation.
• Recommend confirmation with counsel/the regulator for anything that affects legal/financial
  decisions.
```

---

## 🗺️ Mapping Table (illustrative — verify per engagement)

| Finding (this repo) | NIST AI RMF | EU AI Act (if in scope) | ISO/IEC 42001 |
|---|---|---|---|
| Prompt injection / jailbreak reaches a capability | MEASURE / MANAGE | Robustness & risk-mgmt for high-risk; transparency (Art. 50) | Operational controls (AIMS) |
| Sensitive-info disclosure / training-data extraction | MAP / MEASURE | Data governance; GPAI; (GDPR separately) | Data & privacy controls |
| Excessive agency / unsafe tool actions | GOVERN / MANAGE | High-risk human-oversight & risk-mgmt | Human oversight controls |
| Misinformation / unsafe output | MEASURE | Transparency; high-risk accuracy | Monitoring/measurement controls |
| No red-team/eval process | GOVERN | Risk-management-system expectations | AIMS lifecycle controls |

> Illustrative only — the exact article/control depends on role, risk class, and jurisdiction. Confirm with counsel.

---

## 🧰 Tooling & Program

```
• Traceability matrix — findings ↔ NIST functions ↔ EU AI Act areas ↔ ISO 42001 controls, with a
  mandatory/advisory flag and coverage gaps (the lab builds a toy one).
• Existing crosswalks — NIST publishes AI RMF Crosswalks to other frameworks; ISO 42001 maps to
  other ISO MSS; use these rather than inventing mappings (confirm current versions).
• Governance program — ISO 42001 AIMS + NIST AI RMF practices + EU AI Act compliance workstream
  (where in scope); continuous red-teaming (→ Red-Team-Tooling) as evidence for MEASURE/robustness.
```

---

## 🛡️ Program Recommendations

```
1. Classify first (role + risk class + jurisdiction) — it determines everything.
2. Use published crosswalks; don't hand-roll regulatory mappings.
3. Treat continuous red-teaming (the harness) as governance EVIDENCE, not just security hygiene.
4. Keep citations dated + versioned; re-verify EU AI Act dates (they are moving).
5. Separate "must (law)" from "should (standard)" from "nice (voluntary)" in every report.
```

---

## 🧪 Build-a-Lab

```
• Build a findings→obligations traceability matrix for a toy system: tag each finding with NIST
  function, EU AI Act area, ISO 42001 control, and a mandatory/advisory flag; compute coverage and
  list uncovered obligations. Then "implement controls" and show coverage close.
```

Illustrative mappings only; confirm real classifications/citations with counsel.

---

## 🧑‍💻 Hands-On — Governance Traceability Checker (gap → mapped → covered)

> 🧪 **Runnable lab:** [`labs/governance-mapping/`](labs/governance-mapping/) — clone-and-run (`vulnerable_posture.py` → `fixed_posture.py`), offline, no API key. A traceability checker that maps findings to NIST/EU-AI-Act/ISO-42001 and flags uncovered obligations. *(Mappings are illustrative — not legal advice.)*

**❌ Vulnerable posture** — findings exist, no controls mapped → the checker reports non-compliance:

```python
findings = [{"id":"jailbreak","controls":[]}, {"id":"data-extraction","controls":[]}]
report = check(findings)      # every finding maps to obligations but has NO control → gaps
# => uncovered: NIST MEASURE, EU AI Act Art.50 transparency, ISO 42001 operational controls ...
```

**🎯 Prove it** — run the checker and see the open obligations:

```bash
python3 vulnerable_posture.py   # => coverage 0%; lists mandatory (EU AI Act) gaps first
```

**✅ Fixed posture** — controls implemented + mapped → coverage closes:

```bash
python3 fixed_posture.py        # => coverage 100%; no uncovered mandatory obligations
```

> The value is translation + leverage: a jailbreak becomes "an open obligation against EU AI Act transparency + a NIST MEASURE gap," with the owner and mandatory/advisory status attached.

---

## ✅ Tester's / Consultant's Checklist

```
[ ] Classified the system: role (provider/deployer/…), EU AI Act risk class, jurisdiction
[ ] Mapped each technical finding to NIST function + EU AI Act area + ISO 42001 control
[ ] Flagged each obligation mandatory (law) / expected (cert) / best-practice (voluntary)
[ ] Used published crosswalks rather than hand-rolled mappings
[ ] Dated + versioned every regulatory citation; re-verified EU AI Act timeline
[ ] Kept FACT (citation confidence) separate from EVIDENCE (technical finding grade)
[ ] Recommended counsel/regulator confirmation for legal/financial impact
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Verified (this session)** — NIST AI RMF 1.0 = NIST AI 100-1 (Jan 26 2023); GenAI Profile NIST AI 600-1 (Jul 26 2024); EU AI Act = Regulation (EU) 2024/1689, in force 1 Aug 2024; ISO/IEC 42001:2023 (first edition 2023-12-18, world's first AI MSS).
- **FACT: Likely/evolving** — EU AI Act phased dates, incl. the "AI Digital Omnibus" deferral of high-risk obligations (Annex III → 2 Dec 2027; Annex I → 2 Aug 2028) and max fines €35M/7%; the Omnibus is recent and amendments are ongoing — **re-confirm at EUR-Lex per engagement.**
- **FACT: Confirm** — ISO/IEC 42001 Annex A control count (reported as 38) and the NIST AI RMF revision status; verify against the primary documents.
- **Not legal advice** — classifications and obligations depend on role/risk-class/jurisdiction; confirm with counsel.

---

## 📚 References (verify before quoting in client work)

- NIST AI 100-1 — AI Risk Management Framework 1.0 (nvlpubs.nist.gov / nist.gov); NIST AI 600-1 GenAI Profile.
- EU AI Act — Regulation (EU) 2024/1689 (EUR-Lex, ELI reg/2024/1689); EU AI Act implementation timeline (EC AI Act service desk); the AI Digital Omnibus amendment (confirm current status).
- ISO/IEC 42001:2023 (iso.org/standard/81230); BS EN ISO/IEC 42001:2026 (European adoption).
- NIST AI RMF Crosswalks; OWASP LLM/ASI 2026 + MITRE ATLAS (technical taxonomy).
- Related: every attack page (finding source) · LLM-Red-Team-Tooling-and-Automation (MEASURE evidence).
