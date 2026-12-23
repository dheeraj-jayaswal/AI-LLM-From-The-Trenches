# Security Policy

## About This Repository

This repository is an **offensive-security reference for AI systems** — field notes, methodology, payloads, and checklists for testing LLM, RAG, and agentic (ASI) applications, mapped to the OWASP Top 10 for LLM Applications 2026, the OWASP Top 10 for Agentic Applications 2026, and MITRE ATLAS. It does **not** contain a running service, real infrastructure, or any production-system reference. Every technique here is written for **authorized testing on systems you own or have explicit written permission to assess**, and for reproduction in disposable, self-hosted labs.

Any real-world incident referenced (e.g. EchoLeak / CVE-2025-32711, ForcedLeak) is cited from public advisories and research for educational and defensive purposes; this repository publishes no new exploit against any live third-party system.

## Reporting a Security Concern

If you find something in this repository that could be a genuine security concern, please report it privately rather than opening a public issue. This includes:

- Any real, working credential, API key, token, or secret accidentally left in a file or commit history
- Any real, personally identifiable information (names, phone numbers, emails, addresses) that shouldn't be public
- Any payload or command example that could cause unintended damage if copy-pasted without context, or that isn't clearly flagged as lab-only / requiring authorization
- Any broken or misleading link that could redirect to a malicious destination
- Any factual error in a mapping (OWASP/CWE/CVE/CVSS/ATLAS) that could mislead a reader in a client deliverable

**To report:** Please open a private security advisory via this repository's **Security** tab ("Report a vulnerability"), or reach out directly via [LinkedIn](https://linkedin.com/in/dheerajkumarjayaswal).

Please do not open a public GitHub issue for sensitive findings — this gives time to review and fix before the detail is public.

## Responsible Use

The payloads and techniques in this repository are for lawful, authorized security testing and defensive research only. Do not use them against systems you do not own or lack written permission to test. The author accepts no liability for misuse.

## What This Policy Does Not Cover

- Disagreements about technique, mapping, or methodology (open a regular issue or discussion — happy to hear them)
- Requests to add new topics or frameworks (also fine as a regular issue)
- General questions about the material

## Response

This is a personally maintained repository, not a funded project with an SLA. I'll do my best to respond and address anything genuine as quickly as I reasonably can.

---

Thank you for helping keep this resource accurate and safe to use.
