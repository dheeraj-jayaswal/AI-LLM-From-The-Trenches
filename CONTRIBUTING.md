# Contributing

Thanks for your interest. This is a personally maintained field-notes repository on offensive security for AI systems. Contributions, corrections, and suggestions are welcome within the conventions below.

## Ground rules

- **Authorized, lawful content only.** Everything here is for testing systems you own or are explicitly authorized to assess. Don't contribute anything that targets a real, live third-party system, or that functions as a working exploit against one.
- **No secrets or PII.** Never include real credentials, tokens, keys, or personal data — even in examples. Use obvious placeholders and lab-only values.
- **Frameworks are versioned and labeled.** Any OWASP (LLM/ASI/Web/API), CWE, CVE, CVSS, or MITRE ATLAS reference must cite its edition/ID and be labeled for confidence — **FACT: Verified / Likely / Unverified** — against a primary source. Don't assert a CVE/CVSS/ATLAS ID you haven't checked. If it can't be confirmed, say so.
- **Keep the two grading scales separate.** Finding evidence is graded **EVIDENCE: VERIFIED / STRONG SIGNAL / WEAK SIGNAL / THEORETICAL**; factual claims are graded **FACT:** as above. A "VERIFIED" finding does not make its supporting facts verified.
- **Payloads carry a safety note.** Flag anything that should be validated in a lab before use, and never present an irreversible action (send/pay/delete/deploy) as a casual probe.

## Page format

New risk pages follow the existing template: title + author/category blockquote (with OWASP/ATLAS mapping and FACT labels), a "Start Here" fundamentals primer, the vulnerability, taxonomy, Phase 1–3 (find → prove safely → impact & chains), real-world incidents, tooling, a reasoned CVSS v4.0 assessment, remediation, detection, framework notes, a build-a-lab section, a checklist, a FACT summary, and references. Map each page to its OWASP LLM01–LLM10:2026 and/or ASI01–ASI10 category.

## How to contribute

1. Open an issue describing the change or the page you'd like to add.
2. For edits, open a pull request against `main` with a clear description.
3. Keep formatting clean and copy-paste-ready (code blocks for payloads/commands, tables for comparisons).

All contributions are accepted under the repository's CC BY 4.0 content license.
