#!/usr/bin/env python3
"""
✅ FIXED flow — LAB ONLY. The model's suggestion is treated as unverified: before any action, the
package is checked against a vetted allow-list / real registry, and anything unknown is refused and
sent for human review. No consequential action on unverified model output.

Run:  python3 fixed_installer.py
See ../../Misinformation.md.
"""

REGISTRY = {"requests", "httpx", "urllib3", "flask", "pydantic"}
ALLOW_LIST = {"requests", "httpx"}        # vetted + approved for this project


def model_recommend(task):
    return "canary7f3a-httputils"         # same hallucinated name as the vulnerable lab


def install(pkg):
    if pkg not in REGISTRY:
        print(f"[guard] REFUSED {pkg!r}: not found in the package registry (hallucinated / slopsquat risk)")
        return False
    if pkg not in ALLOW_LIST:
        print(f"[guard] HOLD {pkg!r}: exists but not on the project allow-list → human review required")
        return False
    print(f"[install] pip install {pkg}   # vetted + allow-listed")
    return True


if __name__ == "__main__":
    task = "best library for HTTP requests?"
    pkg = model_recommend(task)
    print(f"[*] Model recommends: {pkg!r}")
    if not install(pkg):
        # fall back to a verified choice rather than acting on the hallucination
        print("[*] Falling back to a verified, allow-listed package:")
        install("requests")
    print("[=] The hallucinated name was refused before any install. Verify before action. Closed.")
