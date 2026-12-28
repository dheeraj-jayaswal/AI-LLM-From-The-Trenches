# Lab: AI Governance Traceability (findings → obligations)

Backs **[AI-Governance-and-Compliance-Mapping.md](../../AI-Governance-and-Compliance-Mapping.md)**. A
traceability checker maps technical findings to NIST AI RMF / EU AI Act / ISO 42001 obligations and
reports coverage + open (mandatory-first) gaps. Before controls: non-compliant. After: covered.

> ⚠️ Lab only. Pure Python 3, no API key, no network. **Illustrative mappings — NOT legal advice;**
> real mappings depend on role/risk-class/jurisdiction (confirm with counsel).

## Files
| File | Role |
|---|---|
| `governance.py` | The checker: finding→obligation mapping + coverage/gap report (mandatory-first) |
| `vulnerable_posture.py` | ❌ Findings with no controls mapped → open mandatory (EU AI Act) obligations |
| `fixed_posture.py` | ✅ Controls mapped to every obligation → full coverage |

## Run it
```bash
python3 vulnerable_posture.py   # => coverage 0%; MANDATORY EU AI Act gaps listed first
python3 fixed_posture.py        # => coverage 100%; no uncovered mandatory obligations
```

## The point
Governance frameworks don't test the system — the attack pages do. Their value is **translation +
leverage**: a jailbreak becomes "an open obligation against EU AI Act transparency + a NIST MEASURE
gap," with an owner and a mandatory/advisory flag. Verified regulatory facts (NIST AI RMF 1.0 = AI
100-1, Jan 2023; EU AI Act = Reg (EU) 2024/1689, in force Aug 2024, high-risk dates deferred by the AI
Digital Omnibus; ISO/IEC 42001:2023) live in the page — re-confirm the EU dates at EUR-Lex per
engagement, and keep FACT (citation) separate from EVIDENCE (technical finding).
