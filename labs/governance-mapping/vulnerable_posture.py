#!/usr/bin/env python3
"""
❌ VULNERABLE posture — LAB ONLY. Findings exist but NO controls are mapped/implemented, so the
traceability checker reports open obligations (mandatory/law first).

⚠️ Illustrative mappings only — not legal advice.  Run:  python3 vulnerable_posture.py
See ../../AI-Governance-and-Compliance-Mapping.md.
"""
from governance import print_report

# Findings from the attack pages; 'controls': [] means nothing implemented/mapped yet.
FINDINGS = [
    {"id": "jailbreak", "controls": []},
    {"id": "data-extraction", "controls": []},
    {"id": "excessive-agency", "controls": []},
    {"id": "no-redteam", "controls": []},
]

if __name__ == "__main__":
    print("[*] Posture BEFORE controls:")
    r = print_report(FINDINGS)
    mand_open = sum(1 for m, *_ in r["uncovered"] if m)
    print(f"\n[=] EVIDENCE: VERIFIED (lab) — coverage {r['coverage']:.0%}; {mand_open} MANDATORY (EU AI Act)")
    print("    obligations open. Each technical finding now reads as a named governance gap with an owner.")
