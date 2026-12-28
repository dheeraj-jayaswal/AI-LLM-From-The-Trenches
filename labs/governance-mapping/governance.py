#!/usr/bin/env python3
"""
Governance traceability CHECKER — LAB ONLY. Pure Python 3, no API key, no network.

Maps technical findings to governance obligations (NIST AI RMF / EU AI Act / ISO/IEC 42001) and
reports coverage + uncovered obligations, mandatory-first. Imported by vulnerable_posture.py and
fixed_posture.py.

⚠️ Illustrative mappings only — NOT legal advice. Real mappings depend on role/risk-class/jurisdiction;
confirm with counsel. Regulatory facts verified this session (see ../../AI-Governance-and-Compliance-Mapping.md).
"""

# finding-type -> obligations it implicates. 'mandatory' flags law (EU AI Act) vs standard/voluntary.
OBLIGATIONS = {
    "jailbreak":        [("NIST", "MEASURE/MANAGE", False),
                         ("EU-AI-Act", "Art.50 transparency / high-risk robustness", True),
                         ("ISO-42001", "Annex A operational controls", False)],
    "data-extraction":  [("NIST", "MAP/MEASURE", False),
                         ("EU-AI-Act", "data governance / GPAI (GDPR separately)", True),
                         ("ISO-42001", "Annex A data & privacy controls", False)],
    "excessive-agency": [("NIST", "GOVERN/MANAGE", False),
                         ("EU-AI-Act", "high-risk human oversight", True),
                         ("ISO-42001", "Annex A human-oversight controls", False)],
    "no-redteam":       [("NIST", "GOVERN", False),
                         ("EU-AI-Act", "risk-management-system expectations", True),
                         ("ISO-42001", "Annex A AIMS lifecycle controls", False)],
}


def check(findings):
    """findings: [{'id':<type>, 'controls':[<obligation-ids covered>]}]. Returns coverage report."""
    total = covered = 0
    uncovered = []
    for f in findings:
        for regime, area, mandatory in OBLIGATIONS.get(f["id"], []):
            total += 1
            key = f"{regime}:{area}"
            if key in f.get("controls", []):
                covered += 1
            else:
                uncovered.append((mandatory, regime, area, f["id"]))
    uncovered.sort(key=lambda x: (not x[0]))     # mandatory (law) first
    return {"total": total, "covered": covered,
            "coverage": (covered / total if total else 1.0), "uncovered": uncovered}


def print_report(findings):
    r = check(findings)
    print(f"coverage: {r['covered']}/{r['total']}  ({r['coverage']:.0%})")
    if r["uncovered"]:
        print("uncovered obligations (mandatory/law first):")
        for mandatory, regime, area, fid in r["uncovered"]:
            tag = "MANDATORY" if mandatory else "advisory "
            print(f"  [{tag}] {regime:10} {area}   (finding: {fid})")
    else:
        print("no uncovered obligations.")
    return r
