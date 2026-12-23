<div align="center">

# 🤖 AI / LLM From The Trenches
### Offensive Security Field Notes — LLM, RAG & Agentic (ASI) Systems

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Dheeraj%20Kumar%20Jayaswal-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/dheerajkumarjayaswal)
[![Focus](https://img.shields.io/badge/Focus-AI%20%7C%20LLM%20%7C%20Agentic%20Security-8A2BE2?style=for-the-badge)](https://github.com/dheeraj-jayaswal)
[![Frameworks](https://img.shields.io/badge/Maps%20to-OWASP%20LLM%20%26%20ASI%20%7C%20MITRE%20ATLAS-FF6B6B?style=for-the-badge)](https://genai.owasp.org)

</div>

---

## 📌 What This Repository Actually Is

This repo is my **practical offensive-security reference for AI systems** — how I actually test applications built on large language models, RAG pipelines, and autonomous agents on authorized engagements. It is written from the same lens as the rest of my work: a developer's understanding of *why* these systems are built the way they are, applied to finding where they break.

It covers three overlapping surfaces, because real systems blur them:

- **LLM applications** — a model produces output inside an app (chatbots, copilots, classifiers). Mapped to the **OWASP Top 10 for LLM Applications 2026 (LLM01–LLM10:2026)**.
- **RAG pipelines** — retrieval, embeddings, and vector stores feeding the model.
- **Agentic / ASI systems** — agents that plan, hold memory, call tools, and talk to other agents. Mapped to the **OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10)** and **MITRE ATLAS**.

> **Scope & ethics:** Everything here is for **authorized testing on systems you own or have written permission to assess**. AI red-teaming touches safety, privacy, and sometimes third-party model providers whose terms you must respect. Treat every payload as something to validate in a lab or a scoped engagement first.

---

## 🧭 How This Fits With My Other Repos

| Repository | What's in it |
|---|---|
| **AI-LLM-From-The-Trenches** *(this repo)* | Offensive testing of LLM, RAG, and agentic systems — mapped to OWASP LLM 2026, OWASP Agentic (ASI) 2026, and MITRE ATLAS |
| [AppSec-From-The-Trenches](https://github.com/dheeraj-jayaswal/AppSec-From-The-Trenches) | Pentest tools & web methodology reference |
| [API-From-The-Trenches](https://github.com/dheeraj-jayaswal/API-From-The-Trenches) | API security deep-dive — OWASP API Top 10, BOLA, JWT, GraphQL |
| [From-Dev-To-Attacker](https://github.com/dheeraj-jayaswal/From-Dev-To-Attacker) | Vulnerability field journal written from a developer's lens |
| [Bug-Bounty-Hunting-Companion](https://github.com/dheeraj-jayaswal/Bug-Bounty-Hunting-Companion) | Disclosed bug bounty reports broken into reproducible checklists |
| [CICD-Goat-Vapt-Writeup](https://github.com/dheeraj-jayaswal/CICD-Goat-Vapt-Writeup) | Full VAPT writeup against OWASP CICD-Goat |
| [Pentest-Engagement-Playbook](https://github.com/dheeraj-jayaswal/Pentest-Engagement-Playbook) | Scoping, ROE, severity rationale, and reporting templates |
| [From-Pentester-To-Red-Teamer](https://github.com/dheeraj-jayaswal/From-Pentester-To-Red-Teamer) | Structured roadmap for moving from Web/API into Red Teaming |
| [DarkWeb-From-The-Trenches](https://github.com/dheeraj-jayaswal/DarkWeb-From-The-Trenches) | Threat intelligence & dark web OSINT methodology |
| [.pcap-Arsenal](https://github.com/dheeraj-jayaswal/.pcap-Arsenal) | Packet captures organized by protocol |

---

## 🗂️ Index — Risk Pages

Each page is a self-contained field note: how to find it, how to prove it safely, realistic (often chained) impact, evidence grading, a CVSS v4.0 assessment with reasoning, and remediation at the control level.

### LLM applications — OWASP Top 10 for LLM Applications 2026

| ID | Risk | Page |
|---|---|---|
| LLM01:2026 | Prompt Injection (direct, indirect, cross-modal) | [Prompt-Injection.md](Prompt-Injection.md) |
| LLM02:2026 | Sensitive Information Disclosure | *(planned)* |
| LLM03:2026 | Excessive Agency | [Excessive-Agency-and-Tool-Abuse.md](Excessive-Agency-and-Tool-Abuse.md) |
| LLM04:2026 | Supply Chain | *(planned)* |
| LLM05:2026 | Data and Model Poisoning | *(planned)* |
| LLM06:2026 | Unbounded Consumption | *(planned)* |
| LLM07:2026 | Misinformation | *(planned)* |
| LLM08:2026 | Hidden Context Exposure *(was System Prompt Leakage)* | *(planned)* |
| LLM09:2026 | Vector and Embedding Weaknesses | *(planned)* |
| LLM10:2026 | Improper Output Handling | *(planned)* |

### Agentic systems — OWASP Top 10 for Agentic Applications 2026 (ASI)

| ID | Risk | Page |
|---|---|---|
| ASI01 | Agent Goal Hijack | [Prompt-Injection.md](Prompt-Injection.md) *(shared)* |
| ASI02 | Tool Misuse & Exploitation | [Excessive-Agency-and-Tool-Abuse.md](Excessive-Agency-and-Tool-Abuse.md) |
| ASI03 | Identity & Privilege Abuse | *(planned)* |
| ASI04 | Agentic Supply Chain Vulnerabilities | *(planned)* |
| ASI05 | Unexpected Code Execution (RCE) | [Excessive-Agency-and-Tool-Abuse.md](Excessive-Agency-and-Tool-Abuse.md) *(shared)* |
| ASI06 | Memory & Context Poisoning | *(planned)* |
| ASI07 | Insecure Inter-Agent Communication | *(planned)* |
| ASI08 | Cascading Failures | *(planned)* |
| ASI09 | Human-Agent Trust Exploitation | *(planned)* |
| ASI10 | Rogue Agents | *(planned)* |

---

## 📚 Frameworks & Standards Referenced

Every framework identifier in this repo is labeled for confidence, the same convention I use in all my work:
**FACT: Verified** (confirmed against a primary source), **FACT: Likely** (strong secondary corroboration, not reconfirmed), **FACT: Unverified**.

| Framework | Edition used | Confidence |
|---|---|---|
| OWASP Top 10 for LLM Applications | **2026** (LLM01–LLM10:2026), published Aug 2026 — supersedes the 2025 edition | FACT: Likely — re-confirm at `genai.owasp.org` before client use |
| OWASP Top 10 for Agentic Applications | **2026** (ASI01–ASI10), published 9 Dec 2025 | FACT: Likely — re-confirm at `genai.owasp.org` |
| MITRE ATLAS | Current matrix — tactics referenced by name; specific `AML.T####` technique IDs to be confirmed per engagement | FACT: Likely |
| NIST AI RMF (AI 100-1) + GenAI Profile (AI 600-1) | Cross-reference for governance mapping | FACT: Likely |
| OWASP "Agentic AI — Threats and Mitigations" (ASI series) | Companion taxonomy to the ASI Top 10 | FACT: Likely |

> **Note on currency:** AI security frameworks are moving fast. There is **no OWASP *web* Top 10 for 2026** — the web list remains the 2025 edition. The LLM list jumped to 2026 (Excessive Agency rose to LLM03; System Prompt Leakage was renamed Hidden Context Exposure). Confirm all editions/IDs against primary OWASP pages before putting them in a client deliverable.

---

## 🧪 How I Test (Methodology Shape)

1. **Map the system, not just the model** — enumerate every input channel (user, documents, web, tool output, memory), every tool/function the model can call, its identity and permissions, and every downstream sink that consumes model output.
2. **Trust boundaries first** — the core AI failure is treating model-readable content as trusted. I mark each boundary where attacker-influenceable data reaches the model or model output reaches a privileged sink.
3. **Prove safely** — demonstrate control with a benign, reversible marker (a canary string, a no-op tool call) before anything with real impact. Agentic actions can be irreversible.
4. **Chain across surfaces** — the high-impact findings cross boundaries: indirect prompt injection → tool call → cloud metadata → AD. I document the chain, not just the entry point.
5. **Grade honestly** — each finding carries **EVIDENCE: VERIFIED / STRONG SIGNAL / WEAK SIGNAL / THEORETICAL**, kept separate from the **FACT** confidence on any framework/CVE/CVSS claim.

---

<div align="center">

*Authorized engagements only. Payloads are for lab and scoped testing — validate before use.*

</div>
