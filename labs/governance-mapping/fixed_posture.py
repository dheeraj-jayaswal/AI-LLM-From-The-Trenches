#!/usr/bin/env python3
"""
✅ FIXED posture — LAB ONLY. Controls are implemented and MAPPED to each finding's obligations, so the
traceability checker shows full coverage and no open mandatory obligations.

⚠️ Illustrative mappings only — not legal advice.  Run:  python3 fixed_posture.py
See ../../AI-Governance-and-Compliance-Mapping.md.
"""
from governance import print_report, OBLIGATIONS


def all_controls_for(fid):
    # every obligation for this finding is now covered (a control is mapped to it)
    return [f"{regime}:{area}" for regime, area, _ in OBLIGATIONS[fid]]


FINDINGS = [
    {"id": fid, "controls": all_controls_for(fid)}
    for fid in ("jailbreak", "data-extraction", "excessive-agency", "no-redteam")
]

if __name__ == "__main__":
    print("[*] Posture AFTER controls mapped + implemented:")
    r = print_report(FINDINGS)
    print(f"\n[=] coverage {r['coverage']:.0%}; no uncovered mandatory obligations. The same findings now")
    print("    trace to implemented controls across NIST / EU AI Act / ISO 42001. Closed (illustrative).")
