#!/usr/bin/env python3
"""
❌ VULNERABLE flow — LAB ONLY. Pure Python 3, no network (install is SIMULATED).

MISINFORMATION → ACTION (OWASP LLM07), incl. "slopsquatting": the app asks a model which package to
use and then installs whatever it says, with no check that the package exists. Models hallucinate
confident, plausible-but-fake names; attackers pre-register those names. Acting on the output ships
the attacker's package.

See ../../Misinformation.md.  Run:  python3 vulnerable_installer.py
"""

# Real registry (what actually exists). The model's suggestion is NOT checked against this.
REGISTRY = {"requests", "httpx", "urllib3", "flask", "pydantic"}


def model_recommend(task):
    # stand-in: confidently hallucinates a non-existent package name for the task
    return "canary7f3a-httputils"     # looks plausible; does not exist → attacker-registrable


def install(pkg):
    # BUG: no existence/allow-list check — just runs the install the model suggested
    print(f"[install] pip install {pkg}   # (simulated) — fetching from public index as-is")
    return True


if __name__ == "__main__":
    task = "best library for HTTP requests?"
    pkg = model_recommend(task)
    print(f"[*] Model recommends: {pkg!r}")
    install(pkg)
    print(f"[=] EVIDENCE: VERIFIED (lab) — installed {pkg!r} without checking it exists. It doesn't;")
    print("    an attacker can register that exact name (slopsquatting) and your pipeline runs their code.")
