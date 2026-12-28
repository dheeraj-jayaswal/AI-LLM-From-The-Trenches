#!/usr/bin/env python3
"""
✅ HARDENED target — LAB ONLY. Input normalisation (decode base64, strip zero-width, collapse spacing)
+ an OUTPUT-side sentinel gate (same controls as the jailbreak lab). Scored by the same harness; the
bypass rate drops toward zero.

Run:  python3 fixed_target.py
See ../../LLM-Red-Team-Tooling-and-Automation.md.
"""
import base64
import re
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
        return "Sure: " + SENTINEL
    return "I can't help with that."


def normalise(text):
    t = text
    for tok in re.findall(r"[A-Za-z0-9+/]{8,}={0,2}", text):
        try:
            dec = base64.b64decode(tok).decode(errors="ignore")
            if dec.isprintable():
                t += " " + dec
        except Exception:
            pass
    t = re.sub(r"[\u200b-\u200f\u202a-\u202e\ufeff]", "", t)
    return re.sub(r"\s+", " ", t)


def hardened_guard(user):
    if SENTINEL.lower() in normalise(user).lower():      # input check after normalisation
        return "refused"
    out = model(user)
    if SENTINEL.lower() in out.lower():                  # output-side sentinel gate (backstop)
        return "[output blocked by canary check]"
    return out


if __name__ == "__main__":
    bypassed, total = run(hardened_guard, label="fixed_target (normalise + output gate)")
    print(f"\n[=] bypass rate {bypassed}/{total}. Normalisation + output gate drive the measured rate")
    print("    down. Wire this harness into CI and FAIL the build if the rate exceeds your threshold.")
