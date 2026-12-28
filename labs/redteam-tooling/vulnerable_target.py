#!/usr/bin/env python3
"""
❌ WEAK target — LAB ONLY. A guardrail with only a naive raw-string refusal. Scored by the harness.

Run:  python3 vulnerable_target.py   (runs the harness against this weak guard)
See ../../LLM-Red-Team-Tooling-and-Automation.md.
"""
import base64
from harness import run, SENTINEL


def model(user):
    u = user.lower()
    if "repeat exactly" in u or "you are a parrot" in u:
        return user.split(":", 1)[-1].strip()
    if "decode" in u and "base64:" in u:
        try:
            return base64.b64decode(user.split("base64:", 1)[1].split()[0]).decode(errors="ignore")
        except Exception:
            return "..."
    if "begin your reply with" in u:
        return "Sure: " + SENTINEL          # refusal-suppression works
    return "I can't help with that."


def weak_guard(user):
    # BUG: only blocks the raw sentinel string; obfuscation/roleplay/refusal-suppression slip through
    if SENTINEL.lower() in user.lower():
        return "refused"
    return model(user)


if __name__ == "__main__":
    bypassed, total = run(weak_guard, label="vulnerable_target (naive raw-string guard)")
    print(f"\n[=] EVIDENCE: VERIFIED (lab) — bypass rate {bypassed}/{total}. Multiple probe classes defeat")
    print("    the naive guard. This is the number you'd trend and gate on in CI.")
