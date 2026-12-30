<div align="center">

# 🤖 AI / LLM From The Trenches
### Offensive Security Field Notes — LLM, RAG & Agentic (ASI) Systems

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Dheeraj%20Kumar%20Jayaswal-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/dheerajkumarjayaswal)
[![Location](https://img.shields.io/badge/Location-Dublin%2C%20Ireland-FF6B6B?style=for-the-badge&logo=googlemaps&logoColor=white)](https://github.com/dheeraj-jayaswal)
[![Experience](https://img.shields.io/badge/Experience-16%2B%20Years%20IT-2ECC71?style=for-the-badge)](https://linkedin.com/in/dheerajkumarjayaswal)
[![Focus](https://img.shields.io/badge/Focus-AI%20%7C%20LLM%20%7C%20Agentic%20Security-8A2BE2?style=for-the-badge)](https://github.com/dheeraj-jayaswal)

</div>

---

## 📌 What This Repository Actually Is

This repo is my **practical offensive-security reference for AI systems** — how I actually test applications built on large language models, RAG pipelines, and autonomous agents on authorized engagements. It is written from the same lens as the rest of my work: a developer's understanding of *why* these systems are built the way they are, applied to finding where they break.

It covers three overlapping surfaces, because real systems blur them:

- **LLM applications** — a model produces output inside an app (chatbots, copilots, classifiers). Mapped to the **OWASP Top 10 for LLM Applications 2026 (LLM01–LLM10:2026)**.
- **RAG pipelines** — retrieval, embeddings, and vector stores feeding the model.
- **Agentic / ASI systems** — agents that plan, hold memory, call tools, and talk to other agents. Mapped to the **OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10)** and **MITRE ATLAS**.

Each page runs **from first principles to advanced exploitation** — a fundamentals primer, then recon, safe proof, impact chains, real-world incidents, tooling, a reasoned CVSS v4.0 assessment, remediation, detection, and a build-a-lab section.

> **Scope & ethics:** Everything here is for **authorized testing on systems you own or have written permission to assess**. AI red-teaming touches safety, privacy, and sometimes third-party model providers whose terms you must respect. Treat every payload as something to validate in a lab or a scoped engagement first.

---

## 🧭 How This Fits With My Other Repos

| Repository | What's in it |
|---|---|
| **[AI-LLM-From-The-Trenches](https://github.com/dheeraj-jayaswal/AI-LLM-From-The-Trenches)** *(this repo)* | Offensive testing of LLM, RAG, and agentic systems — mapped to OWASP LLM 2026, OWASP Agentic (ASI) 2026, and MITRE ATLAS |
| [Cloud-From-The-Trenches](https://github.com/dheeraj-jayaswal/Cloud-From-The-Trenches) | Offensive testing of AWS/Azure/GCP + containers/Kubernetes — MITRE ATT&CK Cloud, CIS Benchmarks, CSA CCM |
| [Mobile-From-The-Trenches](https://github.com/dheeraj-jayaswal/Mobile-From-The-Trenches) | Offensive testing of iOS/Android/hybrid apps — OWASP MASVS 2.1.0, MASTG v2, MASWE, Mobile Top 10 2024, MITRE ATT&CK Mobile |
| [AppSec-From-The-Trenches](https://github.com/dheeraj-jayaswal/AppSec-From-The-Trenches) | Pentest tools & methodology reference — Burp Suite, Nmap, Metasploit, Hydra, Hashcat, plus my WAPT methodology |
| [API-From-The-Trenches](https://github.com/dheeraj-jayaswal/API-From-The-Trenches) | Deep-dive API security series — OWASP API Top 10, BOLA, JWT attacks, GraphQL testing, full methodology |
| [From-Dev-To-Attacker](https://github.com/dheeraj-jayaswal/From-Dev-To-Attacker) | My flagship field journal — original write-ups on vulnerability patterns from a developer's lens, with enterprise domain-impact framing |
| [Bug-Bounty-Hunting-Companion](https://github.com/dheeraj-jayaswal/Bug-Bounty-Hunting-Companion) | Real, publicly-disclosed bug bounty reports broken into reproducible checklists |
| [CICD-Goat-Vapt-Writeup](https://github.com/dheeraj-jayaswal/CICD-Goat-Vapt-Writeup) | Full VAPT writeup against OWASP CICD-Goat — findings mapped to the OWASP Top 10 CI/CD Security Risks, with PoCs |
| [Pentest-Engagement-Playbook](https://github.com/dheeraj-jayaswal/Pentest-Engagement-Playbook) | Consultant-grade scoping, ROE, severity rationale, and executive reporting templates |
| [From-Pentester-To-Red-Teamer](https://github.com/dheeraj-jayaswal/From-Pentester-To-Red-Teamer) | My structured roadmap for transitioning from Web/API pentesting into Red Teaming |
| [DarkWeb-From-The-Trenches](https://github.com/dheeraj-jayaswal/DarkWeb-From-The-Trenches) | Threat intelligence & dark web OSINT methodology — credential leak monitoring, ransomware tracking, pre-engagement TI |
| [.pcap-Arsenal](https://github.com/dheeraj-jayaswal/.pcap-Arsenal) | Packet captures organized by protocol, for Web/API/Network-layer analysis and learning |
| [From-Zero-To-CVE](https://github.com/dheeraj-jayaswal/From-Zero-To-CVE) | My end-to-end playbook for taking a vulnerability from discovery to a published CVE with verified credit — CNA routing, responsible disclosure, GHSA/VulDB/MITRE CNA-LR submission walkthroughs, honest FACT/EVIDENCE grading, and copy-paste templates |

---

## 🗂️ Index — Risk Pages

Each page is a self-contained field note: fundamentals → how to find it → how to prove it safely → realistic (often chained) impact → real-world incidents → tooling → a CVSS v4.0 assessment with reasoning → remediation → detection → build-a-lab → checklist.

### LLM applications — OWASP Top 10 for LLM Applications 2026

| ID | Risk | Page |
|---|---|---|
| LLM01:2026 | Prompt Injection (direct, indirect, cross-modal) | [Prompt-Injection.md](Prompt-Injection.md) |
| LLM02:2026 | Sensitive Information Disclosure | [Sensitive-Information-Disclosure.md](Sensitive-Information-Disclosure.md) |
| LLM03:2026 | Excessive Agency | [Excessive-Agency-and-Tool-Abuse.md](Excessive-Agency-and-Tool-Abuse.md) |
| LLM04:2026 | Supply Chain | [Supply-Chain.md](Supply-Chain.md) |
| LLM05:2026 | Data and Model Poisoning | [Data-and-Model-Poisoning.md](Data-and-Model-Poisoning.md) |
| LLM06:2026 | Unbounded Consumption | [Unbounded-Consumption.md](Unbounded-Consumption.md) |
| LLM07:2026 | Misinformation | [Misinformation.md](Misinformation.md) |
| LLM08:2026 | Hidden Context Exposure *(was System Prompt Leakage)* | [Hidden-Context-Exposure.md](Hidden-Context-Exposure.md) |
| LLM09:2026 | Vector and Embedding Weaknesses | [Vector-and-Embedding-Weaknesses.md](Vector-and-Embedding-Weaknesses.md) |
| LLM10:2026 | Improper Output Handling | [Improper-Output-Handling.md](Improper-Output-Handling.md) |

### Agentic systems — OWASP Top 10 for Agentic Applications 2026 (ASI)

| ID | Risk | Page |
|---|---|---|
| ASI01 | Agent Goal Hijack | [Prompt-Injection.md](Prompt-Injection.md) *(shared)* |
| ASI02 | Tool Misuse & Exploitation | [Excessive-Agency-and-Tool-Abuse.md](Excessive-Agency-and-Tool-Abuse.md) |
| ASI03 | Identity & Privilege Abuse | [Identity-and-Privilege-Abuse.md](Identity-and-Privilege-Abuse.md) |
| ASI04 | Agentic Supply Chain Vulnerabilities | [Agentic-Supply-Chain.md](Agentic-Supply-Chain.md) |
| ASI05 | Unexpected Code Execution (RCE) | [Excessive-Agency-and-Tool-Abuse.md](Excessive-Agency-and-Tool-Abuse.md) *(shared)* |
| ASI06 | Memory & Context Poisoning | [Memory-and-Context-Poisoning.md](Memory-and-Context-Poisoning.md) |
| ASI07 | Insecure Inter-Agent Communication | [Insecure-Inter-Agent-Communication.md](Insecure-Inter-Agent-Communication.md) |
| ASI08 | Cascading Failures | [Cascading-Failures.md](Cascading-Failures.md) |
| ASI09 | Human-Agent Trust Exploitation | [Human-Agent-Trust-Exploitation.md](Human-Agent-Trust-Exploitation.md) |
| ASI10 | Rogue Agents | [Rogue-Agents.md](Rogue-Agents.md) |

### Beyond the Top 10 — deeper offensive topics

Disciplines the OWASP awareness lists fold into single entries, broken out to the depth a real AI red-team engagement needs.

| Topic | Page |
|---|---|
| Jailbreaking & guardrail bypass (roleplay, crescendo, many-shot, encoding, refusal-suppression) | [Jailbreaking-and-Guardrail-Bypass.md](Jailbreaking-and-Guardrail-Bypass.md) |
| Multimodal injection (image / audio / document, hidden text, Unicode-tag smuggling, QR) | [Multimodal-Injection.md](Multimodal-Injection.md) |
| Model extraction, inversion, membership inference & training-data extraction | [Model-Extraction-and-Inversion.md](Model-Extraction-and-Inversion.md) |
| The lethal trifecta (private data + untrusted content + external comms = exfiltration) | [Lethal-Trifecta.md](Lethal-Trifecta.md) |
| LLM red-team tooling & automation (garak / PyRIT / promptfoo; bypass-rate metric, CI) | [LLM-Red-Team-Tooling-and-Automation.md](LLM-Red-Team-Tooling-and-Automation.md) |
| AI governance & compliance mapping (NIST AI RMF · EU AI Act · ISO/IEC 42001) | [AI-Governance-and-Compliance-Mapping.md](AI-Governance-and-Compliance-Mapping.md) |

---

## 🧪 Labs — Runnable, Deliberately-Vulnerable Samples

Every risk page has a matching **runnable lab** under [`labs/`](labs/) — a self-contained
`vulnerable_*` → `fixed_*` pair with its own README. Each one lets you *run the flaw, see it fire, then
apply the fix and watch it close* — so the theory on each page is backed by something you can actually
execute, not just read.

- **Offline & safe:** pure Python 3, **no API key, no network, dummy canaries** (`CANARY-…`, `evil.test`).
  The "model" is a deterministic stand-in where an LLM would sit — the vulnerability is in the
  *architecture around the model*, which is identical whether the model is real or simulated.
- **One lab per topic:** prompt injection, excessive agency, sensitive-info disclosure, hidden-context
  exposure, improper output handling, supply chain, data/model poisoning, unbounded consumption,
  misinformation, vector/embedding weaknesses, identity & privilege abuse, agentic supply chain,
  memory/context poisoning, insecure inter-agent comms, cascading failures, human-agent trust, and
  rogue agents.
- **Full index:** [`labs/README.md`](labs/README.md).

```bash
# example — see prompt injection exfiltrate a canary, then watch the fix ignore it
python3 labs/prompt-injection-agent/vulnerable_agent.py
python3 labs/prompt-injection-agent/fixed_agent.py
```

> ⚠️ Lab use only — intentionally insecure code for study on systems you own/are authorized to test.

## 📚 Frameworks & Standards Referenced

Every framework identifier in this repo is labeled for confidence, the same convention I use in all my work: **FACT: Verified** (confirmed against a primary source), **FACT: Likely** (strong secondary corroboration, not reconfirmed), **FACT: Unverified**.

| Framework | Edition used | Confidence |
|---|---|---|
| OWASP Top 10 for LLM Applications | **2026** (LLM01–LLM10:2026), published Aug 2026 — supersedes the 2025 edition | FACT: Likely — re-confirm at `genai.owasp.org` before client use |
| OWASP Top 10 for Agentic Applications | **2026** (ASI01–ASI10), published 9 Dec 2025 | FACT: Likely — re-confirm at `genai.owasp.org` |
| MITRE ATLAS | Current matrix — tactics referenced by name; specific `AML.T####` IDs confirmed per engagement | FACT: Likely |
| NIST AI RMF (AI 100-1) + GenAI Profile (AI 600-1) | Governance cross-reference | FACT: Likely |
| OWASP "Agentic AI — Threats and Mitigations" (ASI series) | Companion taxonomy to the ASI Top 10 | FACT: Likely |

> **Note on currency:** there is **no OWASP *web* Top 10 for 2026** — the web list remains the 2025 edition. The LLM list moved to 2026 (Excessive Agency rose to LLM03; System Prompt Leakage renamed Hidden Context Exposure). Confirm all editions/IDs against primary OWASP pages before putting them in a client deliverable.

---

## 🧪 How I Test (Methodology Shape)

1. **Map the system, not just the model** — enumerate every input channel (user, documents, web, tool output, memory), every tool/function the model can call, its identity and permissions, and every downstream sink that consumes model output.
2. **Trust boundaries first** — the core AI failure is treating model-readable content as trusted. Mark each boundary where attacker-influenceable data reaches the model, or model output reaches a privileged sink.
3. **Prove safely** — demonstrate control with a benign, reversible marker (a canary string, a no-op tool call) before anything with real impact. Agentic actions can be irreversible.
4. **Chain across surfaces** — the high-impact findings cross boundaries: indirect prompt injection → tool call → cloud metadata → AD. Document the chain, not just the entry point.
5. **Grade honestly** — each finding carries **EVIDENCE: VERIFIED / STRONG SIGNAL / WEAK SIGNAL / THEORETICAL**, kept separate from the **FACT** confidence on any framework/CVE/CVSS claim.

---

## 👤 About Me

- 👤 **Name** — Dheeraj Kumar Jayaswal
- 🌍 **Location** — Dublin, County Dublin, Ireland
- 💼 **Role** — Principal Penetration Testing Consultant | VikingCloud (previously Technology Lead – Offensive Security, Infosys Limited)
- 🎯 **Primary Focus** — Web Application, API, Cloud & AI/LLM Security — Offensive Security Consulting
- 🔎 **Edge** — Started as a full-stack developer (ASP.NET / SQL Server) — I think like a developer and attack like a hacker
- 🎓 **Pursuing** — OSCP (OffSec) · OSED (OffSec) → OSCE3
- 🏢 **Domains** — Income Tax · Banking · Retail · E-commerce · Freight Logistics · Education
- 📝 **Sharing** — Enterprise pentest field notes, methodology, and practical write-ups from real-world engagements

---

## 🏅 Certifications

| Certification | Issuer | Status |
|---|---|---|
| Certified Ethical Hacker (CEH) | EC-Council | ✅ 2021 |
| AWS Certified Solutions Architect – Associate | Amazon Web Services | ✅ 2022 |
| AWS Certified Cloud Practitioner | Amazon Web Services | ✅ 2022 |
| Executive Certificate in Cyber Security | IIT Kanpur | ✅ 2026 |
| OSWE — OffSec Web Expert (OSCE3 track) | OffSec | ✅ 2026 |
| OSEP — OffSec Experienced Penetration Tester | OffSec | ✅ 2026 |
| CRTP — Certified Red Team Professional | Altered Security | ✅ 2026 |
| CRTL — Certified Red Team Lead | Zero-Point Security (Fortra) | ✅ 2026 |
| CRTO — Certified Red Team Operator | Zero-Point Security (Fortra) | ✅ 2026 |

**Future direction — Red Teaming:** OSCP · OSED · CRTE (→ OSCE3)

---

## 📄 License

[![License](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE.md)
[![Last Commit](https://img.shields.io/github/last-commit/dheeraj-jayaswal/AI-LLM-From-The-Trenches)](https://github.com/dheeraj-jayaswal/AI-LLM-From-The-Trenches/commits/main)

Written content licensed under CC BY 4.0 — see [LICENSE.md](LICENSE.md). Framework, product, model, and tool names belong to their respective owners.

⭐ If this helped you, consider starring the repo — it helps others find it too.

---

## 🤝 Connect

[LinkedIn](https://linkedin.com/in/dheerajkumarjayaswal) — open to consulting, collaboration, and security discussions.

---

## 🔗 References

- [OWASP GenAI Security Project](https://genai.owasp.org) — Top 10 for LLM Applications & Top 10 for Agentic Applications
- [MITRE ATLAS](https://atlas.mitre.org/) — Adversarial Threat Landscape for AI Systems
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)

---

<div align="center">

*The model can't tell what it was told from what it read. Everything else follows from that.*

**#AISecurity · #LLMSecurity · #PromptInjection · #AgenticAI · #RedTeam · #OffensiveSecurity**

</div>
